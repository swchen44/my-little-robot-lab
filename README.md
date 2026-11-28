# My Little Robot Lab 🦆

從一隻可愛的機器鴨開始，學會真正的機器人工程。

繁體中文國高中自主學習研究庫。課程以興趣、成功體驗、科學探究、學生自主性為主，經費其次。這是研究與課程設計，不是已試教的教材或已驗證的採購清單。

- [總計畫](docs/MASTER_PLAN.md)
- [學習路線與教案](docs/learning/CURRICULUM.md)
- [影音資源](docs/learning/MEDIA.md)
- [機器人與 BOM](docs/research/ROBOTS_BOM.md)
- [模擬器調查](docs/research/SIMULATION.md)
- [原始六個月路線](docs/research/ROADMAP.md)
- [研究題庫](docs/research/RESEARCH_BACKLOG.md)
- [升學及安全](docs/learning/PORTFOLIO_SAFETY.md)
- [研究紀錄模板](docs/templates/EXPERIMENT.md)
- [TODO](TODO.md) · [版本紀錄](CHANGELOG.md) · [維護指南](CONTRIBUTING.md)

## 使用網站

`site/index.html` 可直接在瀏覽器開啟，無需網路（外部教材與模擬器連結除外）。亦可在 repo 根目錄執行 `python -m http.server 8000`，開啟 `http://localhost:8000/site/`。

網站可搜尋、篩選路線、勾選研究/學習任務、控制示意鴨子關節、試算 BOM、輸入實驗數據及下載 CSV。勾選資料只保存在當前瀏覽器，不會上傳 GitHub。不要輸入個人資料。網站使用原創 SVG 示意，非官方照片或物理模擬器。

## 維護與發布

修改 Markdown 或 `data/lab.json` 後執行：

```sh
python -m pip install -r requirements.txt
python tools/build.py
```

將來源與生成的 `site/` 一起提交。GitHub Pages 設定：Settings → Pages → Build and deployment → GitHub Actions。專案內附部署 workflow；必須由具備管理權限的人啟用 Pages。首次發布前請檢查授權及公開內容。

教材版本：v0.1.0，整理對話研究 V1–V5；初始規劃 2026-11-28。所有未驗證的價格、相容性、連結、課程成效不得視為實測。引用外部專案保留原授權，不重新分發其 CAD、模型、影片或程式碼。
