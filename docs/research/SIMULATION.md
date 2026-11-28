# 模擬器整合研究（V4）

物理模擬、AI 訓練框架、控制中介層、Web UI 是不同層級。共同引擎不等於共同模型或相同 Python 套件版本。

| 專案 | 物理模擬候選 | 訓練／整合 | 目前證據與限制 |
|---|---|---|---|
| ESP32/micro:bit | Wokwi／MakeCode | 韌體 | 非完整機器人物理 |
| 自製小車 | Gazebo，先用 TurtleBot3 | ROS 2/Nav2 | 未選定車款 |
| SO-101 | MuJoCo／Gazebo | LeRobot | 官方與社群不同實作 |
| MicroDuck | MuJoCo | MjLab/PPO | 上游入口，待執行 |
| MicroDuck Replica | MuJoCo 候選 | Training Studio | 改版模型需驗證 |
| JoyandAI OpenMicroDuck | 待確認 | 待確認 | 不與其他同名 repo 混淆 |
| XGO-Duck | MuJoCo | RL | 待執行 |
| Open Duck Mini V2 | MuJoCo | Playground | 待執行 |
| 小小白 | MuJoCo | MjLab/ONNX | Web dev 不等於物理模擬 |
| LeKiwi | MuJoCo／Gazebo | 社群整合 | 模型不等於完整控制 |
| XLeRobot | MuJoCo Web／ManiSkill | 操作學習 | ManiSkill 使用不同物理後端，非 MuJoCo 同義 |
| Reachy Mini | 上游模擬方案待核對 | Python | 待驗證 |
| HopeJR | URDF 候選 | LeRobot | 未核實完整流程 |
| ESP32 球形機器人 | 未找到專用 | 自行建模 | 未查到不表示不存在 |
| AI 農夫 | 自行定義 | 數值模擬 | 未定義硬體 |

## 操作入口（前期收錄，尚未本機驗證）

| 平台 | 連結 |
|---|---|
| MicroDuck Sandbox | [線上](https://huggingface.co/spaces/pollen-robotics/microduck-simulator) |
| MicroDuck Arena | [線上](https://huggingface.co/spaces/pollen-robotics/microduck-arena) |
| MicroDuck RL | [GitHub](https://github.com/pollen-robotics/microduck_rl) |
| MicroDuck Challenges | [GitHub](https://github.com/pollen-robotics/microduck-challenges) |
| 小小白 | [GitHub](https://github.com/AI-FanGe/A-MicroRobot-that-can-Rollerskate) |
| SO-101 社群網頁 | [模擬器](https://isaka1022.github.io/so101-sim2real/simulator/) |
| SO-101 LeRobot | [環境](https://huggingface.co/lerobot/so101-tabletop-mujoco) |
| LeKiwi | [模型](https://github.com/SIGRobotics-UIUC/LeKiwi-sim) · [社群](https://github.com/Ekumen-OS/lekiwi) · [Gazebo](https://github.com/mohmedatwa/LeKiwi_GazeboSim) |
| XLeRobot | [網頁](https://vector-wangel.github.io/MuJoCo-GS-Web/) · [文件](https://xlerobot.readthedocs.io/en/latest/simulation/) |
| XGO-Duck | [RL](https://github.com/LuwuDynamics/xgoduck_rl) |
| Open Duck Mini | [Playground](https://github.com/apirrone/Open_Duck_Playground) |
| TurtleBot3 | [Gazebo](https://docs.robotis.com/docs/systems/turtlebot3/simulation/gazebo_simulation/) |
| 電子 | [Wokwi](https://wokwi.com/) · [MakeCode](https://makecode.microbit.org/) |

## 技術分層

MJCF/URDF + mesh + 質量慣量 + 摩擦 + 馬達 → MuJoCo/Gazebo 物理 → MjLab、LeRobot、ROS 2 等訓練或控制框架 → 任務與 UI。STL 只有幾何，不是完整物理模型。MuJoCo CPU viewer 可做基礎觀察；GPU Warp/MjLab 用於平行訓練；Gazebo 適合 ROS 2 與導航；Isaac Sim/Lab 屬選修、需核對硬體規格。

[MuJoCo](https://mujoco.org/) · [MjLab](https://github.com/mujocolab/mjlab) · [Gazebo](https://gazebosim.org/) · [ManiSkill](https://github.com/haosulab/ManiSkill) · [Isaac Lab](https://github.com/isaac-sim/IsaacLab)

## 教師進階實驗（候選指令，不保證當前版本有效）

MicroDuck：clone `https://github.com/pollen-robotics/microduck_rl`，讀 README、鎖定 commit、建立專用 uv 環境，再嘗試 `uv sync` 及 `uv run train Mjlab-Velocity-Flat-MicroDuck --env.scene.num-envs 256`。小小白：clone 上游，在 xiaoxiaobai 子目錄檢查 `make api-dev`（介面）、`make sim`（物理）；在 mjlab_xiaoxiaobai 檢查 `uv run train Mjlab-Velocity-Xiaoxiaobai --env.scene.num-envs 256`。不要在學生第一堂現場安裝；若指令已改，依鎖定版本文件更新。

| 平行環境 | VRAM | 功耗 | steps/s | 訓練時間 | 成功率 |
|---:|---|---|---|---|---|
| 256 | 待測 | 待測 | 待測 | 待測 | 待測 |
| 512 | 待測 | 待測 | 待測 | 待測 | 待測 |
| 1024 | 待測 | 待測 | 待測 | 待測 | 待測 |
| 2048 | 待測 | 待測 | 待測 | 待測 | 待測 |
| 4096 | 待測 | 待測 | 待測 | 待測 | 待測 |

記錄 OS、GPU、driver、Python、commit、seed、步數、模型版本、peak VRAM；先小規模跑通，不宣稱訓練時間。ONNX 部署須核對輸入正規化、動作順序、頻率、致動器與實機安全。不同專案用獨立虛擬環境。

## 統一平台構想

Web UI／Agent → Observe/Act/Reset/Evaluate → robot-specific Adapter → simulation 或 real hardware。先共用任務與測試記錄格式，再考慮 API；不要把瀏覽器的 2D 教具當成 MuJoCo 或實機控制器。SIL、HIL、UT/IT、rosbag2、OTel 皆為進階研究。
