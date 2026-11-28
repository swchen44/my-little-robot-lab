<div align="center">

# 🦆 My Little Robot Lab

**從一隻可愛的機器鴨開始，學會真正的機器人工程。**

*A curiosity-driven robotics and embodied AI learning lab for secondary school students.*

[![Website](https://img.shields.io/badge/Website-GitHub%20Pages-A64C34)](https://swchen44.github.io/my-little-robot-lab/)
[![Pages](https://github.com/swchen44/my-little-robot-lab/actions/workflows/pages.yml/badge.svg)](https://github.com/swchen44/my-little-robot-lab/actions/workflows/pages.yml)
[![Version](https://img.shields.io/badge/Version-v0.1.0-526F55)](CHANGELOG.md)
[![Language](https://img.shields.io/badge/Language-繁體中文-777269)](docs/MASTER_PLAN.md)

### [🌐 立即開啟互動學習網站](https://swchen44.github.io/my-little-robot-lab/)

**https://swchen44.github.io/my-little-robot-lab/**

[學習路線](https://swchen44.github.io/my-little-robot-lab/#routes) · [互動實驗室](https://swchen44.github.io/my-little-robot-lab/#lab) · [中文影音](https://swchen44.github.io/my-little-robot-lab/#media) · [研究題庫](https://swchen44.github.io/my-little-robot-lab/#topics) · [研究進度](https://swchen44.github.io/my-little-robot-lab/#tasks)

</div>

---

## 01｜專案簡介 · About

My Little Robot Lab 是一個以國中、高中學生為核心的繁體中文機器人與具身 AI 自主學習研究平台。透過可愛的機器人、直覺的互動模擬、小型實作及可重複的科學實驗，將數學、物理、電子、程式設計、機械工程與人工智慧串聯起來。

本計畫不以六個月內成為工程師為要求，而以**持續的好奇心、可達成的小成果、自主理解與真實的研究能力**為目標。學生可以選擇適合自己的學習路線，逐步發展為高中自主學習、專題報告、作品集及升學面試素材。

> 看見 → 好奇 → 動手 → 小成功 → 提問 → 理解 → 驗證 → 創造

## 02｜開始探索 · Start here

| 使用者 | 建議入口 |
| --- | --- |
| 國中生／初學者 | [觀看中文影片](https://swchen44.github.io/my-little-robot-lab/#media)，體驗[互動實驗室](https://swchen44.github.io/my-little-robot-lab/#lab) |
| 高中生 | [選擇學習路線](https://swchen44.github.io/my-little-robot-lab/#routes)，查看 [18 週課程](docs/learning/CURRICULUM.md) |
| 家長與教師 | [總計畫](docs/MASTER_PLAN.md)、[升學與安全指引](docs/learning/PORTFOLIO_SAFETY.md) |
| 創客與工程研究者 | [機器人 BOM](docs/research/ROBOTS_BOM.md)、[模擬器研究](docs/research/SIMULATION.md) |
| 專案貢獻者 | [研究待辦](TODO.md)、[維護指南](CONTRIBUTING.md)、[Issues](https://github.com/swchen44/my-little-robot-lab/issues) |

### 五條可切換的學習路線

| 路線 | 學習方向 | 代表成果 |
| --- | --- | --- |
| A · 由淺入深 | micro:bit、感測器、程式與控制 | 第一個互動機器人 |
| B · 深入淺出 | MicroDuck 體驗、關節、步態與 AI | 自訂機器人動作 |
| C · 創客製造 | CAD、3D 列印、組裝與機械結構 | 個人設計的機械模組 |
| D · AI 科學研究 | MuJoCo、強化學習、變因控制 | 可重現的實驗與數據 |
| E · 生活應用 | 語音、視覺、人機互動與環境 | 解決生活問題的原型 |

建議先完成前四週的探索課程，再選定一條主要路線。18 週自主學習與六個月技術研究路線是兩種不同尺度的規劃，不必同時完成。

## 03｜平台特色 · Features

- **手機與電腦友善**：暖色系閱讀版面、左側章節導覽及行動裝置折疊選單。
- **學習路線與進度**：五條路線、40 個階段任務，支援篩選與個人進度紀錄。
- **互動關節教材**：透過 SVG 與拉桿觀察頭部及嘴巴角度；這是 2D 教學示意，不是真實物理模擬。
- **BOM 預算試算**：比較不同機器人平台的規劃成本。
- **科學實驗工具**：輸入摩擦力實驗資料、計算成功率、產生圖表並匯出 CSV。
- **研究題庫**：32 個候選題目，涵蓋機械、控制、AI、人機互動與系統整合。
- **TODO Dashboard**：16 項研究工作、優先度篩選與個人進度匯出。
- **原始研究資料**：Markdown 文件、結案模板、版本紀錄與可搜尋的網頁內容。

個人勾選與實驗資料儲存在當前瀏覽器，不會自動同步到 GitHub。請勿輸入學生姓名、聯絡方式等個人資料。

## 04｜機器人與研究平台 · Robotics platforms

| 平台 | 核心研究方向 | 教育定位 |
| --- | --- | --- |
| [MicroDuck](https://github.com/pollen-robotics/microduck) | 雙足運動、表情、強化學習 | 趣味探索與共同入口 |
| [micro:bit](https://microbit.org/zh-tw/) / ESP32 | 電子、感測器、韌體 | 基礎入門 |
| 兩輪智慧小車 | PID、避障、導航、ROS 2 | 基礎至中階 |
| [SO-101](https://github.com/TheRobotStudio/SO-ARM100) | 機械臂、運動學、抓取、模仿學習 | 中階 |
| [Reachy Mini](https://github.com/pollen-robotics/reachy_mini) | 語音、視覺、人機互動 | 應用型專題 |
| [Open Duck Mini](https://github.com/apirrone/Open_Duck_Mini) 與 MicroDuck 改版 | CAD、致動器、步態控制 | DIY 進階 |
| [小小白](https://github.com/AI-FanGe/A-MicroRobot-that-can-Rollerskate) | 人形控制、滑輪、Sim-to-Real | 進階研究 |
| [LeKiwi](https://github.com/SIGRobotics-UIUC/LeKiwi) / [XLeRobot](https://github.com/Vector-Wangel/XLeRobot) | 移動、抓取與系統整合 | 延伸專題 |

### Simulation First — 模擬優先

以 MuJoCo 為主要物理模擬研究方向、MjLab 為雙足 AI 訓練框架，搭配 Gazebo / ROS 2 與 MakeCode / Wokwi。各專案的模型、套件、馬達參數與實機相容性仍須分別驗證。

- [MicroDuck 線上模擬器](https://huggingface.co/spaces/pollen-robotics/microduck-simulator)
- [MuJoCo](https://mujoco.org/) · [MjLab](https://github.com/mujocolab/mjlab)
- [MakeCode](https://makecode.microbit.org/) · [Wokwi](https://wokwi.com/) · [Gazebo](https://gazebosim.org/)

完整來源及驗證狀態請參閱 [模擬器調查](docs/research/SIMULATION.md)。外部網站與教材連結可能變動。

## 05｜研究文件 · Documentation

| 文件 | 內容 |
| --- | --- |
| [MASTER_PLAN.md](docs/MASTER_PLAN.md) | 教育目標、研究決策與整體計畫 |
| [CURRICULUM.md](docs/learning/CURRICULUM.md) | 五條學習路線、教案與 18 週自主學習 |
| [MEDIA.md](docs/learning/MEDIA.md) | 中文影片、文章與學習資源 |
| [ROADMAP.md](docs/research/ROADMAP.md) | 六個月機器人工程技術路線與原始研究來源 |
| [ROBOTS_BOM.md](docs/research/ROBOTS_BOM.md) | 機器人選型、零件、預算與 3D 列印 |
| [SIMULATION.md](docs/research/SIMULATION.md) | 物理模擬、AI 訓練與跨平台比較 |
| [RESEARCH_BACKLOG.md](docs/research/RESEARCH_BACKLOG.md) | 32 個進階研究題目 |
| [EXPERIMENT.md](docs/templates/EXPERIMENT.md) | 實驗方法、數據、圖表及結案模板 |
| [PORTFOLIO_SAFETY.md](docs/learning/PORTFOLIO_SAFETY.md) | 學習歷程、面試、學生安全與倫理 |
| [QA.md](docs/QA.md) | 驗收紀錄與尚未驗證事項 |
| [TODO.md](TODO.md) | 研究優先度與後續工作 |
| [CHANGELOG.md](CHANGELOG.md) | 版本演進 |
| [CONTRIBUTING.md](CONTRIBUTING.md) | 維護、交接及貢獻規範 |

## 06｜本機執行 · Quick start

一般讀者不需要安裝任何程式，直接使用 [GitHub Pages](https://swchen44.github.io/my-little-robot-lab/) 即可。

開發者可將專案下載至本機：

```bash
git clone https://github.com/swchen44/my-little-robot-lab.git
cd my-little-robot-lab
python -m http.server 8000
```

在瀏覽器開啟 [http://localhost:8000/site/](http://localhost:8000/site/)。

若只是閱讀已生成的網站，也可以直接開啟 `site/index.html`。外部影音與模擬器仍需要網路。

### 修改內容並重新生成網站

建議使用 Python 3.12（與部署 workflow 一致）及獨立虛擬環境。

```bash
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell 可使用 .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python tools/build.py
```

## 07｜專案架構 · Architecture

```text
my-little-robot-lab/
├── README.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── TODO.md
├── docs/
│   ├── MASTER_PLAN.md
│   ├── QA.md
│   ├── learning/          # 課程、影音、升學與安全
│   ├── research/          # 技術調查、BOM、模擬與研究題庫
│   └── templates/         # 實驗及結案模板
├── data/lab.json         # 路線、任務、題目與預算資料
├── tools/
│   ├── build.py          # 靜態網站生成程式
│   └── template.html
├── site/                 # 生成後的 HTML、CSS、JS、Markdown
└── .github/
    ├── workflows/pages.yml
    └── ISSUE_TEMPLATE/
```

```mermaid
flowchart LR
    A["Markdown 研究文件"] --> C["Python 靜態生成"]
    B["JSON 結構化教材"] --> C
    C --> D["HTML / CSS / JS / SVG"]
    D --> E["GitHub Actions"]
    E --> F["GitHub Pages"]
    F --> G["電腦 / 手機 / 平板"]
```

Markdown 與 JSON 為內容來源，`site/` 為生成產物。新增研究時，優先更新來源文件而非直接修改生成後的 HTML。

## 08｜版本與後續計畫 · Roadmap

| 版本 | 方向 | 狀態 |
| --- | --- | --- |
| v0.1.0 | 整合 V1–V5 研究、互動網站與題庫 | 初版已部署 |
| v0.2.0 | 中文影音審查與八堂教案 | 規劃 |
| v0.3.0 | 實體平台選型、Master BOM 與安全核對 | 規劃 |
| v0.4.0 | 模擬器實測、科學實驗教材 | 規劃 |
| v1.0.0 | 經試教與驗證的正式課程 | 長期目標 |

以 [TODO.md](TODO.md) 為研究待辦來源，以 [CHANGELOG.md](CHANGELOG.md) 保存版本演進。GitHub Actions 會在 main 更新後重新生成並部署網站。

## 09｜研究原則、安全與授權

本專案目前為 **v0.1.0 研究與課程規劃草案**，尚未完成學生試教、全部外部資源審查、實機相容性驗證或完整瀏覽器互動驗收。BOM 價格為估算，不是即時報價；實驗模板不得視為實測成果。

- 區分來源事實、估算、研究假設、規劃與實測結果。
- 優先建立成功體驗，再逐步增加工程難度。
- 學習歷程須真實記錄學生個人貢獻、失敗、修正與 AI 協助。
- 未成年學生的鋰電池、馬達、焊接及 3D 列印操作須有適當成人監督；未驗證的供電設計不得直接實作。
- 本專案尚未指定統一授權；公開可讀不等於可任意重製。第三方程式、模型、CAD 與影音依各自原始授權，不在本庫任意重新分發。

歡迎透過 [Issues](https://github.com/swchen44/my-little-robot-lab/issues) 提出錯誤、教材建議或研究方向，詳見 [CONTRIBUTING.md](CONTRIBUTING.md)。

---

<div align="center">

**Learning through curiosity, creation and discovery.**

從好奇，到動手；從動手，到理解；從理解，到創造。

[🌐 學習網站](https://swchen44.github.io/my-little-robot-lab/) · [GitHub 原始碼](https://github.com/swchen44/my-little-robot-lab)

</div>
