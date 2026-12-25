# MCP 整合說明 / MCP Integration — taoyuan-water-service

**本專案未內建 MCP server**，也沒有後端 API 可供 MCP 直接呼叫；對外介面是 GitHub Pages 上的靜態 `data.json`。以下為建議的 tool 映射與自行包裝靜態檔案（本機過濾）的範例；範例未隨專案發布、未經專案測試，採用前請自行驗證。
**This project does not ship a built-in MCP server** (and has no backend API). Below is a suggested tool mapping and an example wrapper over the static `data.json` with local filtering; the example is not shipped or tested with this project.

## 建議 tool 映射 / Suggested tool mapping

全部唯讀；無寫入 tool，更不得包裝「代辦申請/登入官方系統」之類功能。

| 建議 tool | 對應資料 | 類型 | 說明 |
|---|---|---|---|
| `taoyuan_water_services(keyword?)` | `data.json` 的 `service_links` | 唯讀 | 18 項便民服務連結，可依關鍵字在本機過濾 |
| `taoyuan_water_faq(keyword?)` | `data.json` 的 `faq` | 唯讀 | 10 項常見問答與官方連結 |
| `taoyuan_water_business(keyword?)` | `data.json` 的 `business_info` | 唯讀 | 12 個科室業務與公開電話 |
| `taoyuan_water_regulations(keyword?)` | `data.json` 的 `regulations` | 唯讀 | 59 筆法規連結（分類/日期） |
| `taoyuan_water_contact()` | `data.json` 的 `contact`＋`traffic_info` | 唯讀 | 機關公開聯絡與交通資訊 |

注意：`metadata.updated_at` 是檔案產生時間、非官方更新時間；tool 回傳應保留官方 `url`，並提醒以官方網站為準。

## HTTP-to-MCP wrapper 範例 / Example wrapper

以 Python 官方 MCP SDK（`mcp` 套件，FastMCP）包裝靜態檔案的最小範例（需自行安裝 `mcp`、`httpx`）。`BASE` 固定為部署網站，避免任意 URL（SSRF）；關鍵字只在本機過濾，不送往任何伺服器。

```python
# taoyuan_water_service_mcp_wrapper.py — example only, not shipped with this project
import httpx
from mcp.server.fastmcp import FastMCP

BASE = "https://thorughbred78ai-svg.github.io/taoyuan-water-service"
mcp = FastMCP("taoyuan-water-service")

def _data() -> dict:
    r = httpx.get(f"{BASE}/data.json", timeout=15)
    r.raise_for_status()
    return r.json()

def _filter(items: list, keyword: str, fields: tuple) -> list:
    if not keyword:
        return items
    kw = keyword.lower()
    return [i for i in items
            if kw in " ".join(str(i.get(f, "")) for f in fields).lower()]

@mcp.tool()
def taoyuan_water_services(keyword: str = "") -> list:
    """Taoyuan Water Resources Bureau service links (unofficial aggregation;
    verify on the official website before applying)."""
    return _filter(_data()["service_links"], keyword,
                   ("title", "description", "category"))

@mcp.tool()
def taoyuan_water_faq(keyword: str = "") -> list:
    """Frequently asked questions with official links."""
    return _filter(_data()["faq"], keyword, ("question", "answer"))

@mcp.tool()
def taoyuan_water_business(keyword: str = "") -> list:
    """Bureau divisions, responsibilities and public phone numbers."""
    return _filter(_data()["business_info"], keyword,
                   ("title", "description"))

@mcp.tool()
def taoyuan_water_regulations(keyword: str = "") -> list:
    """Water-related regulation links (title, category, date)."""
    return _filter(_data()["regulations"], keyword, ("title", "category"))

@mcp.tool()
def taoyuan_water_contact() -> dict:
    """Public contact and traffic information of the bureau."""
    d = _data()
    return {"contact": d["contact"], "traffic_info": d["traffic_info"],
            "metadata": d["metadata"]}

if __name__ == "__main__":
    mcp.run()
```

MCP client 設定範例（依各 client 格式調整）：

```json
{
  "mcpServers": {
    "taoyuan-water-service": {
      "command": "python3",
      "args": ["/path/to/taoyuan_water_service_mcp_wrapper.py"]
    }
  }
}
```

## 安全 / Safety

- 全部唯讀 tool；`BASE` 應固定，不要讓 tool 接受任意 URL。
- 不得新增登入官方系統、代填申請、輸入個人資料的 tool；只提供官方入口。
- 彙整內容可能過時，回答須附官方 URL 並提醒確認。
- Read-only tools only; never wrap login/application submission.
