# 機器人圖鑑與 Master BOM（初步調查）

價格均為前期研究的規劃估算（NT$），未重新查價、未含運稅；不可當作下單清單。不同版本不相容時不可混搭。學生優先使用可靠整機或預先驗證的套件。

| 平台 | 核心知識 | 預算 | 優先級 |
|---|---|---:|---|
| micro:bit／ESP32 電子平台 | 感測、事件、控制 | 1,170–2,390（ESP32 套件估算） | P0 |
| 兩輪小車 | PID、Encoder、導航 | 1,670–3,400 | P1 |
| SO-101 主從雙臂 | FK/IK、模仿學習 | 6,700–14,200（依套件） | P1 |
| MicroDuck 原版 | 雙足、表情、RL | US$399 前期預購參考 | P0 |
| MicroDuck Replica／OpenMicroDuck | CAD、步態、DIY | 12,000–15,000 | P1 |
| XGO-Duck | 雙足、RL | 套件約 11,264 起，另主控 | P2 |
| Open Duck Mini V2 | STS3215 雙足 | 目標 US$400 以下，待核對 | P1 |
| 小小白 | 20 自由度、滑輪、RL | 約 20,000–25,000（待修正） | P2 |
| Reachy Mini | 語音、視覺、人機互動 | 待查 | P1 |
| LeKiwi／XLeRobot | 移動抓取／雙臂 | 待查 | P2/P3 |
| HopeJR、ESP32 球形機器人、AI 農夫 | 全身控制／移動／環境 | 待查 | 選修 |

## 基礎電子與兩輪車

| 零件 | 數量 | 預算 NT$ |
|---|---:|---:|
| ESP32-S3 N16R8 | 2 | 300–500 |
| MB102 麵包板 | 2 | 80–120 |
| 杜邦線、R/LED/C、按鈕 | 一組 | 190–380 |
| MPU6050 | 2 | 60–120 |
| VL53L0X | 2 | 100–200 |
| SG90 | 2 | 60–120 |
| 邏輯分析儀、電表、USB 線 | 一組 | 480–950 |
| JGA25-370 encoder 馬達 | 2 | 400–800 |
| 馬達驅動器（依堵轉電流選擇） | 1 | 150–350 |
| 車輪、支架、萬向輪、底盤 | 一組 | 340–700 |
| 電池與充電器、DC/DC | 一組 | 500–1,000 |
| 循線、開關、保險絲、螺絲 | 一組 | 280–550 |

底盤、馬達座、感測器座可列印或買現成件；前期的自製車是建議架構，非已驗證的單一車款。採購入口：[iCShop](https://www.icshop.com.tw/)、[祥昌](https://www.sconline.com.tw/)、露天、淘寶。電池及電源需成人確認。

## SO-101（V1）

[上游 SO-ARM100/101](https://github.com/TheRobotStudio/SO-ARM100) · [LeRobot 文件](https://huggingface.co/docs/lerobot/so101) · [Seeed 教學](https://wiki.seeedstudio.com/lerobot_so100m/) · [Waveshare](https://www.waveshare.net/wiki/SO-ARM100/101)

| 零件 | 數量 | 預算／說明 |
|---|---:|---|
| STS3215 C001 / C044 / C046 | 7 / 2 / 3（標準） | 7.4V，依減速比位置指定 |
| Pro 版本 | C001 ×1、C044 ×2、C046 ×3、C018 ×6 | C018 follower 12V；不可混用電源 |
| USB bus servo adapter | 2 | 300–700 |
| 電源 | 2 | 550–900 |
| 馬達線、USB 資料線、夾具、五金 | 一組 | 520–1,100 |
| UVC 相機 | 2 | 800–1,600（選配） |
| PLA | 1 kg | 350–600 |

台灣前期參考： [Waveshare SE 不含列印 6,709](https://www.icshop.com.tw/zh-hant/products/388330300045)、[含列印 9,609](https://www.icshop.com.tw/zh-hant/products/388330300062)、[Seeed Pro 9,975](https://robotkingdom.com.tw/product/so-arm101-ai-arm-kit-pro/)、[列印件 2,310](https://robotkingdom.com.tw/product/so-arm101-3d-parts/)、[組裝 14,175](https://robotkingdom.com.tw/product/so-arm101-ai-arm-kit-pro-3d-assembly/)。Pro 不含列印加獨立列印件為 12,285；價格需重新確認。中國參考 [馬達](https://item.taobao.com/item.htm?id=712179366565)、[控制板](https://detail.tmall.com/item.htm?id=738817173460)、[套件](https://item.taobao.com/item.htm?id=957685951340)。

列印主從雙臂前期清單：Base_motor_holder_SO101、Base_SO101、Motor_holder_SO101_Base、Motor_holder_SO101_Wrist、Under_arm_SO101、Upper_arm_SO101、Rotation_Pitch_SO101、Wrist_Roll_Pitch_SO101 各臂各 1；WaveShare_Mounting_Plate_SO101 各臂 2；leader 加 Handle、Trigger、Wrist_Roll；follower 加 Moving_Jaw、Wrist_Roll_Follower。這份清單與前期 23 件總數描述不完全一致，**以鎖定上游 commit 的實際 STL/3MF 與 BOM 重新點件為準**，不預先承諾件數。材料、填充、列印時間由上游及切片決定。

## 小小白（V2）

[原始專案](https://github.com/AI-FanGe/A-MicroRobot-that-can-Rollerskate) · [原始 BOM](https://github.com/AI-FanGe/A-MicroRobot-that-can-Rollerskate/blob/main/BOM.md) · [訓練文件](https://github.com/AI-FanGe/A-MicroRobot-that-can-Rollerskate/blob/main/mjlab_xiaoxiaobai/README.md)

前期摘要：30 cm、20 DOF、XL330 ×20、Pi Zero 2 W、OpenRB-150、XIAO ESP32S3 Sense、BMI088、MuJoCo/MjLab/ONNX；精確型號與控制頻率待核實。

| 零件 | 數量 | 預算 NT$ |
|---|---:|---:|
| XL330（M288-T 暫估） | 20 | 15,300–17,600 |
| OpenRB-150 | 1 | 800–920 |
| Raspberry Pi Zero 2 W + SD | 1 | 759–859 |
| BMI088 + XIAO ESP32S3 Sense | 各1 | 799–1,139 |
| LCD、MAX98357、喇叭 | 各1 | 230–480 |
| 電池、充電、降壓、開關、安全預留 | 一組 | 800–1,730 |
| 軸承、螺絲、線材及防滑 | 一組 | 630–1,330 |
| PLA 主體、惰輪、滑輪鞋 | 一組 | 240–510 |

前期約 19,558–24,568 的總預算為估算，並非完整報價。可先買 1–2 顆單關節驗證，再決定完整機體。[XL330 官方規格](https://emanual.robotis.com/docs/en/dxl/x/xl330-m288/) · [OpenRB 官方規格](https://emanual.robotis.com/docs/en/parts/controller/openrb-150/) · [ROBOTIS 商店](https://en.robotis.com/) · [採智科技](https://idminer.com.tw/) · [台灣樹莓派](https://piepie.com.tw/)。

**安全阻擋：** 前期發現原始設計的 2S 電池（滿電 8.4V）與 XL330-M288-T 官方工作電壓 3.7–6V 不一致。20 顆馬達的供電電流也需確認。不得依未驗證接線圖直接通電；需成人工程審查穩壓、電流分支、過流保護、共地及電池保護。此處不提供可施工電路。

列印候選：主體 25 件（軀幹 3、頭部 4、手臂 6、腿 12）、惰輪舵盤 4、滑輪鞋 1 套；前期 CAD 重量估約 497.5g，非切片實重。上游提供 3MF、Rhino 3DM；PLA、0.4 mm、0.2 mm、15% 填充、5 盤為前期記錄，正式依檔案確認。重量與慣量不可任意改動。

## MicroDuck 家族（V3）

| 版本 | 馬達 | 上游 |
|---|---|---|
| Pollen 原版 | XL330 系列（前期摘要 15 顆；子型號待查） | [MicroDuck](https://github.com/pollen-robotics/microduck) |
| Replica | Feetech HD-1910 或 XL330，依版本 | [Replica](https://github.com/fanhao375/microduck-replica) · [CAD](https://github.com/fanhao375/microduck-replica-cad) |
| OpenMicroDuck | HD-1910-C001 ×15 | [JoyandAI](https://github.com/JoyandAI/OpenMicroDuck) |
| XGO-Duck | HD1910M（待核對） | [硬體](https://github.com/LuwuDynamics/xgoduck_hardware) |
| Open Duck Mini V2 | STS3215（前期 14 顆，待核對） | [Open Duck Mini](https://github.com/apirrone/Open_Duck_Mini/tree/v2) |

[原廠商店](https://store.pollen-robotics.com/products/microduck) 的 US$399 為前期參考預購價，台灣供貨、運送、稅費尚未確認。原版前期摘要 25 cm、約 800g、腿10/頭頸4/嘴1 DOF，須按現行型號確認。

### OpenMicroDuck 參考 BOM

| 零件 | 數量 | 人民幣參考單價 |
|---|---:|---:|
| HD-1910-C001 | 15 | 118 |
| Radxa ZERO 3W 2GB | 1 | 309 |
| microSD 64GB | 1 | 60–100 |
| Zero Robot HAT | 1 | 228 |
| LSM6DSV16X IMU 轉接板 | 1 | 158 |
| 6700K 軸承 | 3 | 2 |
| ET2216 軸承 | 11 | 3.5 |
| 7.4V 3500mAh 電池 | 1 | 48.9 |

以上按歷史規劃匯率 4.5 約 NT$11,783–11,963，再加 IMX219 相機、音訊、M2 自攻螺絲、馬達線、PLA/TPU、充電及保護，整機約 13,000–15,000。參考 [上游 BOM](https://github.com/JoyandAI/OpenMicroDuck/blob/main/README.md#bom)；以作者指定商品為準。頭、嘴、頸、外殼、大腿、小腿、腳掌與可選滑輪鞋需要列印。PLA/TPU 依上游；XL330 與 HD-1910 版 CAD 不可直接混用。

## BOM 共用策略

STS3215：SO-101 與 Open Duck Mini 有共用潛力；XL330：小小白與 MicroDuck 原版；HD-1910：多個鴨子改版。不同電壓、齒比、韌體、尺寸、通訊協定及接頭不可假設相容。PLA、TPU、部分螺絲、熱縮管、工具可以共用；軸承規格及牙型須逐項確認。馬達替代需重新標定與訓練，不能直接共用 ONNX。

採購順序：先模擬與展示 → 鎖定版本 → 核對 BOM/電源/台灣到貨 → 單關節 → 正常整機 → DIY。價格不是首要決策；優先考量可靠性、中文教材、備件、難度及安全。其他專案入口：[LeKiwi](https://github.com/SIGRobotics-UIUC/LeKiwi)、[XLeRobot](https://github.com/Vector-Wangel/XLeRobot)、[球形機器人候選](https://github.com/AI-FanGe/A-Ball-Robot-based-on-Esp32)、[Reachy Mini](https://github.com/pollen-robotics/reachy_mini)。
