---
name: taoyuan-water-service
description: 查詢桃園市政府水務局便民資訊服務（taoyuan-water-service）彙整的便民服務連結、業務資訊、FAQ、法規連結、交通與聯絡資訊，或本機產生資料/預覽網站、詢問其 API/MCP 整合方式時使用。非官方彙整頁，實際申請以水務局官方網站為準；不代辦申請、不輸入個人資料。
---

# 桃園市政府水務局便民資訊服務 / Taoyuan Water Service Info

創作者 Creator：HHHuang，MIT 授權。整合桃園市政府水務局主網頁資訊的靜態便民查詢頁（GitHub Pages）：18 項便民服務連結、12 個科室業務、10 項 FAQ、59 筆法規連結、政府資訊公開、交通與聯絡資訊，支援關鍵字搜尋與分類篩選（前端本機運作）。
Unofficial static aggregation page; official applications go through the Water Resources Bureau website. Do not submit applications or enter personal data on the user's behalf.

## 用途 / Purpose

- 幫使用者找到正確的官方服務入口（補助申請／資訊查詢／線上申請）、科室業務與公開聯絡方式、FAQ 答案與法規連結，並附上官方 URL。
- **沒有後端伺服器、沒有查詢 API**：對外介面只有靜態頁面與一份 `data.json`；搜尋/篩選是前端 JavaScript 本機運作。Agent 讀 `data.json` 後在本機過濾即可，不要假設有搜尋端點。
- No backend or query API; the interface is the static page plus one `data.json`, filtered client-side.

## 安裝與啟動 / Install & run

```bash
git clone https://github.com/thorughbred78ai-svg/taoyuan-water-service.git
cd taoyuan-water-service
python3 scripts/fetch_data.py          # 產生 docs/data.json（僅標準函式庫，無外部相依）
python3 -m http.server -d docs 8000    # http://127.0.0.1:8000
```

注意：`docs/data.json` **不在 repo 內**（CI 產生），本機預覽前必須先跑 `scripts/fetch_data.py`；直接開 `docs/index.html`（`file://`）會因 `fetch('data.json')` 失敗而顯示載入錯誤。腳本名稱雖為 fetch，實際上**不連任何外部 API**：內容是寫死在腳本內的彙整資料，輸出時蓋上產生時間。GitHub Actions 每天台灣時間上午 10:00（cron `0 2 * * *` UTC）重新產生並部署，push 與手動觸發亦會部署；Pages Source 須選 GitHub Actions。

## API 端點 / Endpoints（靜態檔案）

完整說明見 [docs/API.md](docs/API.md)（該檔位於 Pages 目錄 `docs/` 內，部署後亦可由網站讀取）。`$BASE` 為部署網站根目錄（GitHub Pages 網址或 `http://127.0.0.1:8000`）。全部唯讀、無登入、無 API key。

| 方法 | 路徑 | 用途 | 寫入？ |
|---|---|---|---|
| GET | `/` | 便民查詢頁（HTML，`docs/index.html`） | 否 |
| GET | `/data.json` | 全部彙整資料（服務/業務/FAQ/法規/聯絡等） | 否 |

```bash
BASE=https://thorughbred78ai-svg.github.io/taoyuan-water-service
curl -s "$BASE/data.json" -o data.json
# 本機過濾範例（jq）：
jq '.service_links[] | select(.title + .description | contains("污水"))' data.json
jq '.faq[] | select(.question | contains("接管"))' data.json
jq '.contact' data.json
```

## 輸入輸出 / I/O

`data.json` 頂層鍵：`metadata{title,description,updated_at,version,data_source}`、`service_links[18]{title,url,description,category,icon}`、`gov_info_links[10]{title,url,description}`、`announcements[4]{title,url,description}`、`traffic_info{address,landmark,bus_stop,bus_query,description}`、`business_info[12]{title,phone,fax,official_url,description,services[]}`、`faq[10]{question,answer,links[]}`、`contact{phone,extension,address,service_hotline,outside_hotline,email,hours,website}`、`regulations[59]{title,url,category,date}`。

回答時引用 `metadata.updated_at` 須註明：那是**檔案產生時間**，不是官方資料更新時間；內容為人工彙整的靜態連結，可能與官方現況有落差，重要事項請連回官方頁確認。

## 限制與安全 / Limitations & safety

- 非官方彙整頁（頁面 footer 亦註明「實際申請請以官方網站為準」）：連結、電話、法規日期可能過時；Agent 應附官方 URL 並提醒確認，不要把彙整內容當官方公告。
- 部分服務連結指向需登入的官方系統（如污水/水肥相關系統）或 `http://` 網址：Agent **不得代使用者登入、填表、送出申請或輸入個人資料**，只能提供入口與說明，由使用者自行辦理。
- 聯絡資訊為機關公開資訊（總機、公開信箱、地址）；不要蒐集或外傳使用者個人資料。
- 唯讀靜態檔案、無寫入介面；不要對 `$BASE` 發送寫入請求，也不要高頻抓取官方網站。

## MCP

本專案**未內建 MCP server**。建議 tool 映射與靜態檔案 wrapper 範例見 [mcp/README.md](mcp/README.md)。
No built-in MCP server; see [mcp/README.md](mcp/README.md) for a suggested tool mapping and wrapper example.
