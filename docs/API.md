# API 說明 / API Reference — taoyuan-water-service

依 `scripts/fetch_data.py`、`docs/index.html` 與 `.github/workflows/taoyuan-water-service.yml` 實際盤點。本專案**沒有後端伺服器與查詢 API**（非 axum／非任何 Web 框架）：Python 腳本把寫死在腳本內的彙整資料輸出為 `docs/data.json`，GitHub Actions 部署 `docs/` 到 GitHub Pages，前端以 `fetch('data.json')` 載入後在本機搜尋/篩選。Agent 的介面就是這份靜態 JSON，GET、唯讀、無登入、無 API key。
Inventoried from the actual generator script and front-end. There is no backend server or query API; the interface is the single static `data.json`, read-only GET with no authentication. (This file lives in `docs/`, the Pages root, so it is also served by the deployed site.)

`$BASE` = 部署網站根目錄（GitHub Pages，例如 `https://thorughbred78ai-svg.github.io/taoyuan-water-service`，或本機預覽 `http://127.0.0.1:8000`）。除下表外無其他資料路徑；沒有搜尋、分類或分頁端點（皆為前端本機運作）。

| 方法 Method | 路徑 Path | 說明 Description |
|---|---|---|
| GET | `/` | 便民查詢頁（`docs/index.html`） |
| GET | `/data.json` | 全部彙整資料（CI 產生，不在 repo 內） |

## GET /data.json

```bash
curl -s "$BASE/data.json" -o data.json
jq '.metadata' data.json
jq -r '.service_links[] | "\(.category)\t\(.title)\t\(.url)"' data.json
jq '.faq[] | select(.question | contains("污水"))' data.json
jq -r '.regulations[] | select(.category == "自治條例") | .title' data.json
```

頂層結構（筆數依腳本內資料盤點）：

| 鍵 Key | 型別 | 內容 |
|---|---|---|
| `metadata` | object | `title`、`description`、`updated_at`（產生時間）、`version`、`data_source` |
| `service_links` | array[18] | 便民服務：`title`、`url`、`description`、`category`（補助申請/資訊查詢/線上申請）、`icon` |
| `gov_info_links` | array[10] | 政府資訊公開：`title`、`url`、`description` |
| `announcements` | array[4] | 訊息公告入口：`title`、`url`、`description` |
| `traffic_info` | object | `address`、`landmark`、`bus_stop`、`bus_query`、`description` |
| `business_info` | array[12] | 科室業務：`title`、`phone`、`fax`、`official_url`、`description`、`services[]` |
| `faq` | array[10] | 常見問答：`question`、`answer`、`links[{title,url}]` |
| `contact` | object | `phone`、`extension`、`address`、`service_hotline`、`outside_hotline`、`email`、`hours`、`website`（機關公開資訊） |
| `regulations` | array[59] | 法規連結：`title`、`url`、`category`、`date`（民國日期字串） |

錯誤處理：`data.json` 不存在時回 404（本機未先產生、或 CI 產生失敗但 `continue-on-error` 仍部署舊 `docs/` 時可能發生）；前端此時顯示「資料載入失敗」。Agent 遇到 404 應回報資料未產生，不要捏造內容。

## 資料產生介面（本機/CI）/ Data generation

```bash
python3 scripts/fetch_data.py   # 輸出 docs/data.json；僅用標準函式庫（json/os/datetime）
python3 -m http.server -d docs 8000
```

- 腳本**不呼叫任何外部 API**（CI 安裝的 `requests` 實際未被使用）；內容為腳本內寫死的彙整資料，修改內容須編輯 `scripts/fetch_data.py` 的常數後重新產生。
- `metadata.updated_at` 是產生當下時間（`datetime.now()`，無時區），每日排程（台灣時間 10:00，cron `0 2 * * *` UTC）重新產生**不會**自動取得官方最新內容；判斷內容新舊須對照官方網站。
- `docs/data.json` 不提交進 repo；本機產生的檔案請勿誤 commit（repo 無 `.gitignore`，提交前檢查 `git status`）。

## 安全與限制 / Security & limitations

- 唯讀靜態檔案、無登入、無寫入介面；不要嘗試 POST/PUT/DELETE。
- 非官方彙整：連結與資訊可能過時，實際申請與公告以桃園市政府水務局官方網站（https://wrb.tycg.gov.tw/）為準。部分連結為 `http://` 或需登入的官方系統，Agent 不得代為登入、填表或輸入個人資料。
- Unofficial aggregation; verify against the official bureau website. Never log in or submit applications on the user's behalf.
