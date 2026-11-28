# 原始六個月技術路線（V1）

研究起點：Ronin 的 [How to become a Robotics Engineer in 6 months (RESOURCES)](https://technologiee.substack.com/p/how-to-become-a-robotics-engineer)。前期對話定位的 [X 貼文](https://x.com/DeRonin_/status/2095180126359105955) 與 [編輯版本](https://agientry.com/en/articles/robotics-engineer-six-month-roadmap) 為待重新核對的來源。此處為原創摘要及教育改編，不是全文翻譯或作者授權課程。

| 月 | 成人工程路線 | 國高中改編 |
|---|---|---|
| 1 | 電路、Python、Linux、Git、量測 | 影片、MicroDuck、MakeCode、簡單感測 |
| 2 | MCU、ESP32、PWM、Encoder、PID | 單關節、兩輪車、觀察平衡 |
| 3 | CAD、3D 列印、SO-101 | 客製化零件、機械臂模擬 |
| 4 | ROS 2 Jazzy、Gazebo Harmonic、Nav2、SLAM | 選修導航；雙足模擬實驗 |
| 5 | FK/IK、控制、OpenCV、MoveIt 2 | 單變因實驗、物體分類或步態 |
| 6 | LeRobot、ACT、RL、VLA、MuJoCo | 選修 AI 訓練、展示與反思 |

## 技術共同基礎

感測 → 狀態估計 → 決策 → 控制 → 致動 → 回饋。馬達需區分一般 PWM servo、帶 encoder 的 DC 馬達、串列智慧 servo。FK/IK 是關節與末端位置的映射，動力學則考慮力與運動。RL 從獎勵學策略，模仿學習從示範資料學策略，兩者不等於大型語言模型。

## 工程延伸（教師／進階學生）

需求 → 設計 → 實作 → UT → IT → SIL → HIL → 實機驗收；每一階段定義輸入、輸出、驗收條件。未來可研究 rosbag2、OpenTelemetry、AI Agent 自動化、可重現實驗與跨機器人 Adapter，先不列為國中必修。
