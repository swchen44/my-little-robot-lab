# 維護與交接指南

Markdown 是研究敘述的來源；data/lab.json 是路線、任務、BOM 試算及題庫的結構化來源；site/ 是生成產物。新增文件需加入 tools/build.py 的頁面索引。執行 build 並檢查 diff 後一起 commit。

建議分支：main 保持可發布，research/主題、feat/功能分支透過 PR 審查。版本 v0.x 為研究／試教草案，v1.0 待實際課程驗證。每次更新 CHANGELOG，保留以前的資料與更正原因。TODO 的 P0/P1/P2 是優先順序，不是完成度；只有證據充分才標完成。網站個人勾選是本機進度，不能改變 repo 官方狀態。

研究工作流程：提出問題 → 查官方與社群來源 → 區分來源／估算／假設／實測 → 列限制 → 實驗 → 保存數據和 commit → PR → 更新網站。不得把成人或 AI 成果當學生本人完成。公開 repo 不放私人紀錄、金鑰、受限制模型或未授權照片。未明確指定本專案授權，暫不擅自替作者選授權；第三方依上游條款。

發布：建立 public repo，push main，GitHub Settings → Pages → GitHub Actions；workflow 驗證 build 並部署 site/。檢查 Actions 與 Pages URL。若 GitHub App 無 workflow 寫入權限，使用有授權的 Git CLI 或將 site/ 複製到 repo docs/ 專用部署目錄（避免覆蓋研究文件），再調整 Pages 設定。
