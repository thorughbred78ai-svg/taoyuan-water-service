#!/usr/bin/env python3
"""Telegram query/push example for taoyuan-water-service.

Standard library only. Reads the deployed static data.json (services,
FAQ, regulations, contact info); there is no backend server. The bot
token is read from the environment and never stored in this repository.
Only chat IDs in TELEGRAM_ALLOWED_CHAT_IDS may query or subscribe.
Unofficial aggregation; official applications go through the bureau site.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
import urllib.request
from pathlib import Path
from typing import Any

BASE = os.environ.get(
    "WATER_SERVICE_BASE",
    "https://thorughbred78ai-svg.github.io/taoyuan-water-service",
).rstrip("/")
STATE_PATH = Path(os.environ.get("TELEGRAM_STATE_PATH", "telegram_subscriptions.json"))
PUSH_INTERVAL_SECS = int(os.environ.get("TELEGRAM_PUSH_INTERVAL_SECS", "86400"))
MAX_MESSAGE = 3900
ERROR_HINT = f"請確認資料站可連線且 data.json 已產生（{BASE}/data.json）。"
PUSH_TITLE = "🔔 水務局便民資訊新增項目"

HELP = """桃園水務局便民資訊查詢 / Taoyuan Water Resources Bureau services
/services [關鍵字] - 便民服務入口（補助／查詢／線上申請）
/faq [關鍵字] - 常見問答
/regulations [關鍵字] - 相關法規連結
/announcements - 訊息公告入口
/contact - 聯絡資訊（電話、地址、服務時間）
/subscribe [關鍵字] - 訂閱新增項目推播（新連結才推，不補推）
/unsubscribe、/subscriptions - 取消／查看訂閱
/id - 顯示 chat id（設定白名單用）
也可直接輸入：服務、聯絡、法規
非官方彙整，實際申請與公告以水務局官方網站為準；本 bot 不代辦申請。"""


def allowed_chat_ids() -> set[str]:
    raw = os.environ.get("TELEGRAM_ALLOWED_CHAT_IDS", "")
    return {part.strip() for part in raw.split(",") if part.strip()}


def is_authorized(chat_id: Any) -> bool:
    return str(chat_id) in allowed_chat_ids()


def clip(text: str) -> str:
    return text if len(text) <= MAX_MESSAGE else text[: MAX_MESSAGE - 20] + "\n…（已截斷）"



def get_data() -> dict[str, Any]:
    req = urllib.request.Request(BASE + "/data.json",
                                 headers={"Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _matches(item: dict[str, Any], keyword: str) -> bool:
    if not keyword:
        return True
    haystack = " ".join(str(item.get(k) or "") for k in
                        ("title", "description", "category", "question", "answer"))
    return keyword in haystack


def format_links(items: list[dict[str, Any]], heading: str, limit: int = 8) -> str:
    if not items:
        return f"{heading}\n查無符合項目。"
    lines = [f"{heading}（共 {len(items)} 項，顯示 {min(limit, len(items))}）"]
    for item in items[:limit]:
        category = f"［{item['category']}］" if item.get("category") else ""
        lines.append(f"• {category}{item.get('title', '?')}")
        if item.get("description"):
            lines.append(f"  {item['description']}")
        if item.get("url"):
            lines.append(f"  {item['url']}")
    return clip("\n".join(lines))


def format_faq(items: list[dict[str, Any]], limit: int = 5) -> str:
    if not items:
        return "❓ 常見問答\n查無符合項目。"
    lines = [f"❓ 常見問答（共 {len(items)} 項，顯示 {min(limit, len(items))}）"]
    for item in items[:limit]:
        lines.append(f"\nQ：{item.get('question', '?')}")
        lines.append(f"A：{item.get('answer', '')}")
        for link in item.get("links") or []:
            lines.append(f"  {link.get('title', '')} {link.get('url', '')}".strip())
    return clip("\n".join(lines))


def format_contact(data: dict[str, Any]) -> str:
    c = data.get("contact") or {}
    traffic = data.get("traffic_info") or {}
    lines = [
        "☎️ 桃園市政府水務局聯絡資訊",
        f"電話：{c.get('phone', '03-303-3688')}"
        + (f"（{c['extension']}）" if c.get("extension") else ""),
        f"地址：{c.get('address') or traffic.get('address', '')}",
        f"服務專線：{c.get('service_hotline', '1999')}"
        f"／{c.get('outside_hotline', '03-2189000')}",
        f"電子郵件：{c.get('email', '')}",
        f"服務時間：{c.get('hours', '')}",
        f"官方網站：{c.get('website', 'https://wrb.tycg.gov.tw/')}",
    ]
    if traffic.get("bus_stop"):
        lines.append(f"公車站牌：{traffic['bus_stop']}")
    meta = data.get("metadata") or {}
    if meta.get("updated_at"):
        lines.append(f"（資料產生時間 {meta['updated_at']}，內容新舊請對照官方網站）")
    return clip("\n".join(lines))


def matching_items(data: dict[str, Any], keyword: str = "") -> list[dict[str, Any]]:
    """Link items across sections; id hashes title+url so pushes de-duplicate."""
    items: list[dict[str, Any]] = []
    for section in ("service_links", "announcements", "regulations"):
        for entry in data.get(section) or []:
            if _matches(entry, keyword):
                key = f"{section}:{entry.get('title', '')}:{entry.get('url', '')}"
                items.append({
                    "id": hashlib.sha256(key.encode("utf-8")).hexdigest()[:16],
                    "title": str(entry.get("title") or ""),
                    "body": f"• {entry.get('title', '?')}\n  {entry.get('url', '')}",
                })
    return items


def fetch_items(keyword: str = "") -> list[dict[str, Any]]:
    return matching_items(get_data(), keyword)


def format_items(items: list[dict[str, Any]], heading: str, limit: int = 8) -> str:
    body = "\n".join(i["body"] for i in items[:limit])
    return clip(f"{heading}（{len(items)} 項）\n{body}\n以水務局官方網站為準。")


def load_state() -> dict[str, Any]:
    if not STATE_PATH.exists():
        return {"subscriptions": {}}
    try:
        data = json.loads(STATE_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {"subscriptions": {}}
    if not isinstance(data.get("subscriptions"), dict):
        data["subscriptions"] = {}
    return data


def save_state(state: dict[str, Any]) -> None:
    tmp = STATE_PATH.with_suffix(STATE_PATH.suffix + ".tmp")
    tmp.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(STATE_PATH)


def subscribe(chat_id: Any, keyword: str, state: dict[str, Any]) -> str:
    items = fetch_items(keyword)
    state["subscriptions"][str(chat_id)] = {
        "keyword": keyword,
        "seen_ids": [str(i["id"]) for i in items],
    }
    save_state(state)
    return (f"已訂閱「{keyword or '全部'}」警戒推播"
            f"（目前 {len(items)} 項警戒作為基準，不補推；新出現警戒才推）。")


def new_push_messages(state: dict[str, Any]) -> list[tuple[str, str]]:
    """Return (chat_id, text) for newly appearing items; updates state."""
    messages: list[tuple[str, str]] = []
    changed = False
    for chat_id, sub in list(state.get("subscriptions", {}).items()):
        keyword = str(sub.get("keyword") or "")
        items = fetch_items(keyword)
        seen = set(sub.get("seen_ids") or [])
        fresh = [i for i in items if str(i["id"]) not in seen]
        if fresh:
            messages.append((chat_id, format_items(
                fresh, f"{PUSH_TITLE}（{keyword or '全部'}）")))
        sub["seen_ids"] = [str(i["id"]) for i in items]
        changed = True
    if changed:
        save_state(state)
    return messages


def handle_command(command: str, arg: str) -> str | None:
    if command == "/services":
        data = get_data()
        items = [i for i in data.get("service_links") or [] if _matches(i, arg)]
        return format_links(items, f"🧭 便民服務{('：' + arg) if arg else ''}")
    if command == "/faq":
        data = get_data()
        return format_faq([i for i in data.get("faq") or [] if _matches(i, arg)])
    if command == "/regulations":
        data = get_data()
        items = [i for i in data.get("regulations") or [] if _matches(i, arg)]
        return format_links(items, f"📜 相關法規{('：' + arg) if arg else ''}")
    if command == "/announcements":
        return format_links(get_data().get("announcements") or [], "📢 訊息公告入口")
    if command == "/contact":
        return format_contact(get_data())
    return None


ALIASES = {"服務": "/services", "聯絡": "/contact", "法規": "/regulations"}


def handle_text(chat_id: Any, text: str, state: dict[str, Any]) -> str:
    text = (text or "").strip()
    if text in {"/id", "id"}:
        return f"chat id: {chat_id}\n請將此值加入 TELEGRAM_ALLOWED_CHAT_IDS 後重新啟動。"
    if not is_authorized(chat_id):
        return "未授權的 chat。請先傳 /id，並由管理者加入白名單。"
    if text in ALIASES:
        text = ALIASES[text]
    parts = text.split(maxsplit=1)
    command = parts[0].split("@", 1)[0].lower() if parts else ""
    arg = parts[1].strip() if len(parts) > 1 else ""
    try:
        if command in {"/start", "/help"}:
            return HELP
        if command == "/subscribe":
            return subscribe(chat_id, arg, state)
        if command == "/unsubscribe":
            existed = state["subscriptions"].pop(str(chat_id), None) is not None
            save_state(state)
            return "已取消訂閱。" if existed else "目前沒有訂閱。"
        if command == "/subscriptions":
            sub = state["subscriptions"].get(str(chat_id))
            return f"目前訂閱：{sub.get('keyword') or '全部'}" if sub else "目前沒有訂閱。"
        result = handle_command(command, arg)
        if result is not None:
            return result
    except Exception as exc:  # keep bot alive; never echo token-bearing URLs
        return f"查詢失敗：{type(exc).__name__}。{ERROR_HINT}"
    return HELP


class Telegram:
    def __init__(self, token: str):
        self.base = f"https://api.telegram.org/bot{token}"

    def call(self, method: str, payload: dict[str, Any]) -> dict[str, Any]:
        req = urllib.request.Request(
            f"{self.base}/{method}",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=40) as resp:
            return json.loads(resp.read().decode("utf-8"))

    def send(self, chat_id: Any, text: str) -> None:
        self.call("sendMessage", {"chat_id": chat_id, "text": clip(text),
                                  "disable_web_page_preview": True})


def run_bot() -> int:
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "")
    if not token:
        print("TELEGRAM_BOT_TOKEN is required", file=sys.stderr)
        return 2
    if not allowed_chat_ids():
        print("TELEGRAM_ALLOWED_CHAT_IDS is empty; only /id will answer", file=sys.stderr)
    tg = Telegram(token)
    state = load_state()
    offset = 0
    next_push = time.monotonic() + PUSH_INTERVAL_SECS
    while True:
        try:
            data = tg.call("getUpdates", {"offset": offset, "timeout": 5})
            for update in data.get("result", []):
                offset = max(offset, int(update.get("update_id", 0)) + 1)
                message = update.get("message") or {}
                chat_id = (message.get("chat") or {}).get("id")
                if chat_id is not None and message.get("text"):
                    tg.send(chat_id, handle_text(chat_id, message["text"], state))
            if time.monotonic() >= next_push:
                for chat_id, text in new_push_messages(state):
                    if is_authorized(chat_id):
                        tg.send(chat_id, text)
                next_push = time.monotonic() + PUSH_INTERVAL_SECS
        except KeyboardInterrupt:
            return 0
        except Exception as exc:
            print(f"polling error: {type(exc).__name__}", file=sys.stderr)
            time.sleep(5)


def dry_run() -> int:
    data = get_data()
    print(format_contact(data))
    print()
    print(format_links(data.get("service_links") or [], "便民服務", limit=3))
    return 0


def self_test() -> int:
    os.environ["TELEGRAM_ALLOWED_CHAT_IDS"] = "123"
    state: dict[str, Any] = {"subscriptions": {}}
    assert "未授權" in handle_text(999, "/services", state)
    assert "123" in handle_text(123, "/id", state)
    data = {
        "service_links": [{"title": "污水系統公告範圍", "category": "資訊查詢",
                           "description": "查詢公告地區", "url": "https://example.invalid/a"}],
        "announcements": [],
        "regulations": [{"title": "下水道法", "url": "https://example.invalid/b"}],
        "contact": {"phone": "03-303-3688", "extension": "3600"},
    }
    assert "污水系統公告範圍" in format_links(data["service_links"], "服務")
    assert "03-303-3688" in format_contact(data)
    items = matching_items(data, "污水")
    assert len(items) == 1 and items[0]["title"] == "污水系統公告範圍"
    assert len(matching_items(data)) == 2
    print("self-test ok")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="offline logic test")
    parser.add_argument("--dry-run", action="store_true",
                        help="run the query path and print, no Telegram")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if args.dry_run:
        try:
            return dry_run()
        except Exception as exc:
            print(f"dry-run 失敗：{type(exc).__name__}。{ERROR_HINT}", file=sys.stderr)
            return 1
    return run_bot()


if __name__ == "__main__":
    raise SystemExit(main())
