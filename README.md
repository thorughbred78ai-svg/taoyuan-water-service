# Taiwan Water Service — Citizen water info in one portal

> **Maintenance status: frozen / 維護狀態：凍結。** No new features; security/dependency fixes only. For active development see [taiwan-gov-application-portal](https://github.com/thorughbred78ai-svg/taiwan-gov-application-portal) (Taiwan government application portal). 本專案已凍結新功能，僅修安全與依賴問題；現役開發請見 [taiwan-gov-application-portal](https://github.com/thorughbred78ai-svg/taiwan-gov-application-portal)。


<a id="english"></a>

> **Pain point:** Residents hunt across bureau pages for water services. This portal gathers Taoyuan Water Resources Bureau public information.

[English](#english) | [繁體中文](#zh-tw)

**One-line install:** `git clone https://github.com/thorughbred78ai-svg/taoyuan-water-service && cd taoyuan-water-service  # see README below / GitHub Pages`

![Screenshot](docs/screenshot.png)

**Ecosystem:** [Taiwan GIS AI](https://github.com/thorughbred78ai-svg/taiwan-gis-ai) · [Gov Data MCP](https://github.com/thorughbred78ai-svg/taiwan-gov-data-mcp) · [Showcase](https://thorughbred78ai-svg.github.io/)

---

<a id="zh-tw"></a>

# taoyuan-water-service
# 便民資訊服務

> 整合水務主管機關主網頁各項資訊，設計成容易查詢的頁面，讓一般民眾輕鬆了解補助申請、業務資訊、常見問答、交通資訊、政府資訊公開與線上服務。

## 功能特色

- **便民服務入口**：18 項水務主管機關線上服務連結，按「補助申請」「資訊查詢」「線上申請」分類
- **交通資訊**：水務主管機關地址、公車站牌、乘車規劃指引
- **政府資訊公開**：會計專區、統計專區、補助專區等 10 項公開資訊
- **業務資訊一覽**：12 個科室業務說明與服務項目
- **常見問答 (FAQ)**：10 項民眾常見問題與解答
- **相關法規**：水利法、河川管理辦法、下水道等重要法規連結
- **聯絡資訊**：電話、地址、服務時間、電子郵件、官方網站
- **搜尋功能**：支援關鍵字搜尋所有內容
- **分類篩選**：按類別快速篩選便民服務、業務資訊、常見問答、政府資訊公開
- **自動更新**：每天上午 10:00 自動更新資料並部署網站

## 使用方式

### 1. Fork 本專案

點擊 GitHub 頁面右上角的「Fork」按鈕，將本專案複製到您的帳號下。

### 2. 啟用 GitHub Pages

1. 進入專案的 **Settings > Pages**
2. **Source** 選擇 **GitHub Actions**
3. 系統會自動部署網站

### 3. 手動執行（可選）

進入 **Actions** 頁籤，選擇「便民資訊服務」工作流程，點擊 **Run workflow** 手動觸發更新。

## 便民服務入口

| 服務項目 | 類型 | 說明 |
|----------|------|------|
| 申報案件查詢 | 資訊查詢 | 水路加蓋、水路報廢、水路搭排、水路遷移、溜池報廢、區域排水構造物等案件進度 |
| 桃園網路e指通 | 線上申請 | 線上申辦各項水務相關業務，查詢申辦度 |
| 水利設施參訪預約系統 | 線上申請 | 預約參訪水資源回收中心、文青水園、滯洪池、生態親水園區等設施 |
| 檔案應用專區 | 線上申請 | 申請閱覽、抄錄或複製本局檔案資料 |
| 容積移轉專區 | 資訊查詢 | 各河川容積移轉實施計畫、得申請土地清冊 |
| 污水系統公告範圍 | 資訊查詢 | 查詢污水下水道系統公告使用地區範圍 |
| 水情資訊網 | 資訊查詢 | 即時雨量、水位、淹水警戒、土石流警戒 |
| 下水道雲端智慧管理系統 | 補助申請 | 污水案件獎勵補助申請、水肥證線上申請、用戶排水設備許可申請 |
| 地下水管理智慧平台 | 資訊查詢 | 地下水即時抽水資料、週期用水報表、設備管理 |
| 重大點源放流水監測查詢系統 | 資訊查詢 | 重大污染源放流水自動連續監測資訊 |
| 龜山水肥站水肥投入預約系統 | 線上申請 | 水肥站投入預約服務 |
| 市管河川及區域排水公開資訊 | 資訊查詢 | 市管河川及區域排水相關公開資訊 |
| 下載專區 | 資訊查詢 | 水利工程減碳指引、治理計畫說會資料、污水下水道申請審查手冊等 |
| 電子書 | 資訊查詢 | 水務主管機關相關電子書籍與宣導資料 |
| 相關網站連結 | 資訊查詢 | 水務相關外部網站連結彙整 |
| 重大計畫進度查詢 | 資訊查詢 | 水務主管機關各項重大工程計畫執行進度 |
| 常用服務 | 資訊查詢 | 民眾常用各項水務服務連結彙整 |
| 污水下水道排水設備接管融資專案 | 補助申請 | 污水下水道用戶排水設備接管融資相關資訊 |

## 交通資訊

- **地址**：33043 桃園區成功路一段32號7樓（桃園國小旁、郵政總局對面）
- **公車**：最近站牌為「桃園郵局」，可至公車動態資訊網查詢乘車規劃

## 政府資訊公開

- 會計專區、利衝迴避身分揭露專區、公展公告區、公共設施維護管理資訊
- 統計專區、性別主流化專區、個人資料保護專區
- 辦理政策及業務宣導之執行情形、國家賠償事件收結情形、補助專區

## 聯絡資訊

- **電話**：03-303-3688（局本部轉3600）
- **地址**：33043 桃園區成功路一段32號7樓
- **服務專線**：1999（境內）/ 03-2189000（外縣市）
- **電子郵件**：wrb@tycg.gov.tw
- **服務時間**：星期一至星期五 上午 8:00-12:00、下午 1:00-5:00
- **官方網站**：https://wrb.tycg.gov.tw/

## 技術說明

本專案使用以下技術：

- **GitHub Actions**：自動化資料生成與部署（每天上午 10:00 執行）
- **Python**：靜態 JSON 資料生成（不依賴外部 API，避免連線異常）
- **GitHub Pages**：靜態網站託管
- **純 HTML/CSS/JavaScript**：前端無需任何框架，開啟即看

## Telegram 查詢與推播範例

[`telegram/`](telegram/) 提供標準函式庫 Python Bot 範例：`/services`、`/faq`、`/regulations`、`/contact` 指令查詢部署站靜態 `data.json` 與新增項目訂閱推播。token 只走環境變數、chat id 白名單，詳見 [telegram/README.md](telegram/README.md)。

### Telegram query & push example

[`telegram/`](telegram/) contains a standard-library Python bot example: `/services`, `/faq`, `/regulations`, `/contact` queries against the deployed static `data.json` plus new-item subscription pushes. Token via environment only, chat-ID allow-list; see [telegram/README.md](telegram/README.md).
## 授權

本專案採用 MIT License 授權。資料來源為水務主管機關官方網站。

## 授權 / License

本專案採用 MIT License，詳見 [LICENSE](LICENSE)。創作者：HHHuang。

This project is licensed under the MIT License. See [LICENSE](LICENSE). Creator: HHHuang.

## AI Agent / Skill / MCP

- **Skill**：[SKILL.md](SKILL.md) — AI agent 操作指南（觸發情境、本機產生資料/預覽、靜態資料介面、限制與安全）。本專案無後端伺服器，對外介面為部署網站的唯讀 `data.json`；非官方彙整，實際申請以水務主管機關官方網站為準，不代辦申請、不輸入個人資料。
- **API**：[docs/API.md](docs/API.md) — 依實際產生腳本與前端盤點的靜態檔案表、curl/jq 範例與欄位說明。
- **MCP**：本專案**未內建 MCP server**；建議 tool 映射與靜態檔案 wrapper 範例見 [mcp/README.md](mcp/README.md)。

- **Skill**: [SKILL.md](SKILL.md) — AI agent operating guide (triggers, local data generation/preview, static-data interface, limitations & safety). No backend server; the interface is the read-only `data.json`. Unofficial aggregation — official applications go through the bureau website; never submit applications or personal data on the user's behalf.
- **API**: [docs/API.md](docs/API.md) — static-file table inventoried from the actual generator/front-end, curl/jq examples, field reference.
- **MCP**: no built-in MCP server; see [mcp/README.md](mcp/README.md) for a suggested tool mapping and wrapper example.

---

## Offline behaviour / 離線行為

- 繁體中文：本機服務與內嵌 UI 可離線開啟，但上游資料查詢需連線至官方來源（部分來源另需 API 金鑰）；斷網或來源失敗時資料無法更新、可能缺漏或過期，不得視為即時狀態或安全結論（無法判讀不等於安全）。本套未提供 service worker 離線快取。
- English: The local service and embedded UI open offline, but upstream data queries require reaching the official sources (some also need an API key); when the network or a source fails the data cannot update and may be missing or stale — never treat it as live state or a safety conclusion (cannot-judge is not safe). No service-worker offline cache is provided.


Dual-licensed under MIT OR Apache-2.0; see `LICENSE` and `LICENSE-APACHE`. 本專案採 MIT OR Apache-2.0 雙授權。
