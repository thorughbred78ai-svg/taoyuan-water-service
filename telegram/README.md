# Telegram 查詢與推播範例 / Telegram query & push example

以 Python 標準函式庫（免安裝套件）讀取本專案部署網站的靜態 `data.json`（便民服務、FAQ、法規、聯絡資訊），提供 Telegram 指令查詢與新增項目訂閱推播。本專案無後端伺服器；非官方彙整，實際申請與公告以水務主管機關官方網站為準，本 bot 不代辦申請、不輸入個人資料。

A standard-library-only Python example that reads this project's deployed static `data.json` (services, FAQ, regulations, contacts) for Telegram queries and new-item subscription pushes. No backend server; unofficial aggregation — official applications go through the bureau website.

## 安全 / Security

- Bot token 只從環境變數 `TELEGRAM_BOT_TOKEN` 讀取，**不要寫入 repo、不要貼到公開聊天室**。
- 只有 `TELEGRAM_ALLOWED_CHAT_IDS` 白名單內的 chat 可查詢與訂閱；未授權者僅能用 `/id` 取得自己的 chat id。
- 訂閱狀態存於本機 `telegram_subscriptions.json`（已列入 `telegram/.gitignore`），不含 token。

The token is read only from `TELEGRAM_BOT_TOKEN`; never commit it. Only allow-listed chat IDs can query or subscribe; others can only use `/id`.

## 啟動 / Run

向 BotFather 建立自己的 bot，然後：

```bash
export TELEGRAM_BOT_TOKEN='（向 BotFather 取得，勿寫入 repo）'
export TELEGRAM_ALLOWED_CHAT_IDS='（你的 chat id，多個以逗號分隔）'
python3 telegram/bot.py
```

不知道 chat id 時，先只設 token 啟動，對 bot 傳 `/id`，再把回覆值加入白名單並重新啟動。

可選環境變數：`WATER_SERVICE_BASE`（預設 GitHub Pages 網址，本機預覽可設 `http://127.0.0.1:8000`）、`TELEGRAM_PUSH_INTERVAL_SECS`（推播檢查間隔，預設 86400 秒）、`TELEGRAM_STATE_PATH`。

## 指令 / Commands

| 指令 | 說明 |
|---|---|
| `/services [關鍵字]` | 便民服務入口 |
| `/faq [關鍵字]` | 常見問答 |
| `/regulations [關鍵字]` | 相關法規連結 |
| `/announcements` | 訊息公告入口 |
| `/contact` | 聯絡資訊 |
| `/subscribe [關鍵字]` | 訂閱新增項目推播（以目前項目為基準，不補推） |
| `/unsubscribe、/subscriptions` | 取消／查看訂閱 |
| `/id` | 顯示 chat id |

也可直接輸入「服務」「聯絡」「法規」。

## 測試 / Test

```bash
python3 telegram/bot.py --self-test          # 離線邏輯測試
python3 -m unittest discover -s telegram -v  # 單元測試（含 mock 推播去重）
python3 telegram/bot.py --dry-run            # 執行查詢路徑並印出，不連 Telegram
```

## 限制 / Limitations

- 範例採 long polling、單機 JSON 狀態，適合個人／小規模使用；多人正式服務請改 webhook、資料庫與權限控管。
- 推播依項目（標題＋連結）雜湊去重；資料為彙整快照，每日重新產生不會自動取得官方最新內容，內容新舊請對照官方網站。
- Pushes de-duplicate by item (title + URL) hash. The data is an aggregated snapshot; verify currency against the official bureau website.
