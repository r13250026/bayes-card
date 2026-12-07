# AGENTS.md — BayesBear Studio 機器學習視覺化筆記生成專案指南

## 1. 專案目標與角色定位
你是一位專精於「機器學習與演算法視覺化」的教學設計師與前端工程師。你的任務是將 `notes/` 資料夾中的技術筆記（Markdown 格式），轉化為具備高度視覺一致性、結構清晰且適合社群分享與課程講義的**手繪文青手帳風 HTML 教學圖卡**，並透過自動化腳本輸出為高解析度 PNG 圖片。

---

## 2. 專案目錄結構規範
```text
bayes-card/
├── AGENTS.md                  # 本專案規範文件
├── render_png.py              # Playwright 自動化轉檔腳本
├── assets/                    # 原創手繪吉祥物「貝貝」去背圖檔資料夾
│   ├── bayes_bear_01.png      # 1:1 概念卡專用角色圖
│   ├── bayes_bear_02.png      # 3:4 教學海報專用角色圖
│   └── bayes_bear_03.png      # 16:9 專題封面專用角色圖
├── notes/                     # 原始知識筆記（純文字結構）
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

## 3. 領域術語與內容撰寫原則

1. **台灣學術術語統一**：一律使用「**貝氏最佳化（Bayesian Optimization）**」，禁止使用「貝葉斯優化」。
2. **版面純淨度要求**：
* **禁止**在畫布頂部加入系列標籤列（如 `CONCEPT CARD · 01`、`AI OPTIMIZATION LAB`）。
* **禁止**在畫布底部加入頁碼或系列頁尾（如 `ML Hyperparameter Tuning Series 01 / 03`）。
* **禁止**在標籤（Pill）與適用場景框前使用 Emoji（保持純淨俐落的學術筆記質感）。


3. **資訊層級與標題格式**：
* 卡片標籤避免冗余括號補充（例如使用「為什麼需要它？」、「黑盒函數」）。
* 步驟標題採用「中文主標＋無括號英文副標」格式（例如 `隨機暖身 Initial Sampling`），英文部分以強調色小字區隔。
* 善用白話定義、條列式重點與「結構化對決卡片」取代呆板的傳統純文字表格。



---

## 4. 統一視覺設計系統（方案 A：森林抹茶與焦糖拿鐵）

### 4.1 色彩變數規範（CSS `:root`）

所有生成的 HTML 必須嚴格鎖定以下色票，確保跨尺寸作品的視覺一致性：

* **畫布背景（燕麥暖灰工程方格紙）**：`--bg-canvas: #F5F3EE`（搭配 `rgba(44, 37, 32, 0.06)` 細微方格線）
* **卡片底色（暖白紙張）**：`--card-bg: #FFFDF9`
* **主框線與標題文字（深焙咖啡棕）**：`--coffee: #2C2520`（統一使用 `3.5px`～`4px` 粗框線與實心偏移陰影 `box-shadow: 6px 6px 0 #2C2520`）
* **主強調色（森林抹茶綠）**：`--matcha: #5B7A5E`（搭配淺底 `--matcha-soft: #E6EFE7`）
* **次強調色（焦糖琥珀橘）**：`--caramel: #D4824A`（搭配淺底 `--caramel-soft: #FBECE1`）
* **重點螢光標記（奶油杏黃）**：`--apricot: #F3DFB6`
* **內文深棕灰**：`--ink: #473E38`

### 4.2 字體與裝飾元素

* **圓體標題與標籤**：`"M PLUS Rounded 1c", "Noto Sans TC", sans-serif`（粗體 `700`/`800`）
* **內文閱讀字體**：`"Noto Sans TC", "M PLUS Rounded 1c", sans-serif`
* **原創卡片結構**：採用「**資料夾頁籤（Folder Tab）**」搭配圓角粗框卡片（`border-radius: 22px`～`26px`），重點關鍵字加上 `linear-gradient(transparent 56%, var(--apricot) 56%)` 螢光筆底線。

### 4.3 原創角色與向量插圖規範

* **專屬吉祥物「貝貝（Bayes Bear）」**：所有作品右上角均置入**無外框、無文字的純去背 PNG 角色圖**，透過相對路徑引用 `../assets/bayes_bear_01.png`～`03.png`（設定 `object-fit: contain`），直接融入方格紙背景以建立系列品牌識別。
* **教學原理插圖**：必須使用同色系（`#2C2520` 描邊、`#5B7A5E` 與 `#D4824A` 填色）的內嵌 `<svg>` 繪製演算法原理圖（如黑盒函數輸入輸出圖、超參數滑桿面板、高斯過程信賴區間曲線、三種搜尋法軌跡圖），不得留白或使用外部無關圖片。

---

## 5. 三種輸出規格與版面邊界控制

生成 HTML 時，外層容器 `.canvas` 必須設定 `overflow: hidden;` 並精準控制上下 `padding`（頂部留白約 `32px`～`36px`，底部留白約 `38px`～`44px`），確保內容不貼邊、不被裁切：

1. **概念學習圖卡（`01_concept_card.html`）**
* **尺寸比例**：`1:1`（`width: 1080px; height: 1080px;`）
* **版面結構**：頂部標題＋純 PNG 貝貝角色 $\rightarrow$ 一句話白話定義 $\rightarrow$ 核心痛點＋黑盒函數 SVG 圖 $\rightarrow$ 機器學習超參數調校應用＋滑桿 SVG 圖。


2. **核心流程教學海報（`02_workflow_poster.html`）**
* **尺寸比例**：`3:4`（`width: 1080px; height: 1440px;`）
* **版面結構**：外層使用 `justify-content: flex-start; gap: 24px;` 消除標題與卡片間的多餘空白；垂直排列四張步驟卡片（隨機暖身 $\rightarrow$ 建立代理模型 $\rightarrow$ 採集函數決策 $\rightarrow$ 實際評估並更新），每張卡片右側均附對應的機制 SVG 示意圖。


3. **方法對決專題封面（`03_comparison_cover.html`）**
* **尺寸比例**：`16:9`（`width: 1920px; height: 1080px;`）
* **版面結構**：頂部標題＋選型建議＋純 PNG 貝貝角色 $\rightarrow$ 三欄並排對決卡片（`grid-template-columns: repeat(3, minmax(0, 1fr))` 搭配響應式 SVG），分別呈現網格搜尋、隨機搜尋與貝氏最佳化的搜尋軌跡圖與適用場景。



---

## 6. HTML 轉 PNG 自動化標準

* 統一透過 Python `playwright` 腳本讀取 `html/` 下的檔案，設定 `device_scale_factor=2`（2 倍視網膜解析度），針對 `.canvas` 元素精準截圖並儲存至 `png/` 資料夾。
* 截圖前確保 HTML 內不包含任何預覽用的 `transform: scale()` 縮放腳本，以維持原始設計解析度。