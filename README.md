# Bayes Card — 機器學習視覺化筆記生成 Agent

**Bayes Card** 是一個結合結構化知識筆記（Markdown）、統一視覺設計系統（`AGENTS.md`）與自動化渲染引擎（HTML + CSS + SVG + Playwright）的教學視覺圖卡生成專案。

本專案以**貝氏最佳化（Bayesian Optimization）**為示範主題，將技術概念轉化為三種不同尺寸與用途的「手繪文青手帳風」教學視覺作品，並由原創吉祥物 **貝貝（Bayes Bear）** 貫穿全系列，確保跨版面、跨用途的高度風格一致性。

---

## 專案特色

* **跨尺寸高度風格一致**：嚴格鎖定「方案 A：森林抹茶與焦糖拿鐵」色票、圓體字型與資料夾頁籤卡片結構，完美適配社群圖卡、教學海報與簡報封面。
* **原創角色與向量原理圖**：搭配原創手繪吉祥物「貝貝（Bayes Bear）」去背角色圖，並以同色系內嵌 `<svg>` 繪製黑盒函數、高斯過程信賴區間與搜尋軌跡對比圖，取代呆板的純文字表格。
* **零失真高解析度輸出**：透過 Python `Playwright` 以 2 倍視網膜解析度（`device_scale_factor=2`）直接擷取 `.canvas` 畫布，避免文生圖模型常見的繁體中文亂碼與比例飄移問題。

---

## 專案目錄結構

```text
bayes-card/
├── README.md                  # 專案總覽與使用說明（本文件）
├── AGENTS.md                  # AI Agent 視覺設計系統與生成規範
├── render_png.py              # Playwright 自動化高畫質轉檔腳本
├── assets/                    # 原創吉祥物「貝貝」去背角色圖檔
│   ├── bayes_bear_01.png      # 1:1 概念圖卡專用角色圖
│   ├── bayes_bear_02.png      # 3:4 教學海報專用角色圖
│   └── bayes_bear_03.png      # 16:9 專題封面專用角色圖
├── notes/                     # 原始知識筆記（純文字 Markdown）
│   ├── 01_concept_card.md
│   ├── 02_workflow_poster.md
│   └── 03_comparison_cover.md
├── html/                      # 生成的 HTML 視覺排版檔
│   ├── 01_concept_card.html
│   ├── 02_workflow_poster.html
│   └── 03_comparison_cover.html
└── png/                       # 最終輸出的高畫質 PNG 成品
    ├── 01_concept_card.png
    ├── 02_workflow_poster.png
    └── 03_comparison_cover.png

```

---

## 視覺設計系統（Design System）

所有設計規範均定義於 `AGENTS.md`，並在 HTML 的 `:root` CSS 變數中嚴格鎖定：

| 設計元素 | 規格設定 | 色碼 / 數值 |
| --- | --- | --- |
| **畫布底色** | 燕麥暖灰工程方格紙 | `#F5F3EE`（`rgba(44, 37, 32, 0.06)` 方格線） |
| **卡片底色** | 暖白筆記紙張 | `#FFFDF9` |
| **主框線與標題** | 深焙咖啡棕（粗框＋實心硬陰影） | `#2C2520`（`3.5px`～`4px` 框線） |
| **主強調色** | 森林抹茶綠 | `#5B7A5E`（淺底 `#E6EFE7`） |
| **次強調色** | 焦糖琥珀橘 | `#D4824A`（淺底 `#FBECE1`） |
| **重點螢光標記** | 奶油杏黃半高螢光筆底線 | `#F3DFB6` |
| **字體排版** | 圓體標題＋思源黑體內文 | `M PLUS Rounded 1c` / `Noto Sans TC` |

---

## 三款輸出作品規格

1. **`01_concept_card.png`（`1:1` 概念學習圖卡｜`1080 × 1080px`）**
* **用途**：適合社群媒體（IG / FB）快速知識科普。
* **內容**：一句話白話定義、黑盒函數兩大痛點 SVG 示意圖、機器學習超參數調校應用。


2. **`02_workflow_poster.png`（`3:4` 核心流程教學海報｜`1080 × 1440px`）**
* **用途**：適合課程講義與直式教學海報。
* **內容**：拆解貝氏最佳化運作四步驟（隨機暖身 $\rightarrow$ 建立代理模型 $\rightarrow$ 採集函數決策 $\rightarrow$ 實際評估並更新），每步皆附機制圖解。


3. **`03_comparison_cover.png`（`16:9` 方法對決專題封面｜`1920 × 1080px`）**
* **用途**：適合簡報首頁、影片縮圖與專題文章封面。
* **內容**：三欄並排對決卡片，透過 SVG 搜尋軌跡圖直觀比較網格搜尋（Grid Search）、隨機搜尋（Random Search）與貝氏最佳化的收斂效率。

---

## 快速開始（HTML 轉 PNG）

### 1. 環境安裝

確保本機已安裝 Python 3.8+，並安裝 `playwright` 與 Chromium 瀏覽器核心：

```bash
pip install playwright
playwright install chromium

```

### 2. 執行批次轉檔

於專案根目錄執行自動化轉檔腳本，即可將 `html/` 內的網頁批次輸出為高解析度 PNG 至 `png/` 資料夾：

```bash
python render_png.py

```

---

## 授權與規範

* 本專案生成的視覺圖卡與原創角色 **貝貝（Bayes Bear）** 僅供教學展示與學術筆記交流使用。
* 若需擴充新主題圖卡，請務必遵循 `AGENTS.md` 中的色彩變數、術語統一（台灣學術慣用語「貝氏最佳化」）與版面邊界規範。