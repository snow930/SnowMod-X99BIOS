# 华南金牌 X99-BD3 V1.35（定制版 BIOS）

> **适用主板**：HUANANZHI X99-BD3 V1.35（单路 LGA2011-3，16 MB SPI Flash）  
> **验证状态**：⚠️ 暂未实机测试  
> **快速入口**：[📦 下载 Release 刷写套件 (X99-BD3-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD3/X99-BD3-flash-kit.zip)

基于华南金牌 **X99-BD3 V1.35** 原厂 16 MB 固件 [`bak/X9BD3011.bin`](bak/X9BD3011.bin)（`$FID = X9BD3011`，2023-11-18）深度定制。集成了 **SnowMod v5** 动态 E5 v3 鸡血与 IA/CLR/SA 三路负压、功耗墙 PCU CSR 同步、隐藏超频菜单解锁、原厂原生 Resizable BAR 开箱启用以及中英对照与批注菜单。

---

## ✨ 刷完能带来什么？

- **E5 v3 全核动态鸡血 + E5 v4 直插兼容**：精准清理 `0x306F2` 微码并保留 E5 v4 微码与 `MPDT`，支持菜单自由限频，动态放宽功耗墙并解除 `PpmInitialize` 覆写锁死，插 E5 v4 自动跳过倍频解锁。
- **三路独立负压调节（SnowMod v5）**：支持核心（IA）、环形总线（CLR）与非核心/系统代理（SA）三路独立负压降压（`5–110 mV`，`5 mV` 步进），默认 `0 mV` 零风险起步且**`偏移符号` 已默认设为 `[-]`**；同时解锁隐藏超频菜单（原厂已开放内存时序调节）。
- **原厂原生 Resizable BAR 开箱启用（免工具）**：保留原厂原生 `PciBus` ReBAR 引擎，默认开启 `Above 4G` 与 `Re-Size BAR`、关闭 CSM，清 CMOS 后直接生效，**无需运行 `ReBarState.exe`**。
- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置 `SimSun 16px` 点阵字库，全固件 0 缺字，并保留原厂 SMBIOS 机型识别。
- **Win11 微码安全旁路**：附带 `WIN11_MCUPDATE_TOGGLE.bat`，微软官方签名替换方案规避 Win11 24H2/25H2 删微码蓝屏修复循环。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **核对主板型号与未实机提醒**：本固件仅限 **HUANANZHI X99-BD3 V1.35**（单路 LGA2011-3，16 MB SPI Flash）使用。当前处于 **⚠️ 暂未实机测试** 状态，虽已完成全部底层校验与反汇编审计，仍请核对主板型号并做好原片备份。
> 2. **刷写时请在 `[1]` 甜点默认版 与 `[2]` 原版默认版（`_DEF`）之间选对版本**：
>    - **`[1]` 甜点默认版**（`BD3ZH_8M.bin` / `BD3ZH.ROM`，绝大多数用户首选）：默认开启鸡血总开关、C2 封装限制（关 C3/C6）、纯 UEFI（关 CSM）与原生 ReBAR，适合近十年支持 UEFI GOP 的主流显卡。
>    - **`[2]` 原版默认版**（`BD3ZH_DEF_8M.bin` / `BD3ZH_DEF.ROM`，老显卡/无 GOP 亮机卡专用）：完整保留全部魔改功能，但恢复原厂默认设置（**默认开启 CSM、关闭 Above 4G/ReBAR**），避免老显卡刷完黑屏。
> 3. **强烈建议优先仅刷 8MB BIOS 区**：请优先使用 [`FLASH_WINDOWS_BD3_BIOS_ONLY.bat`](FLASH_WINDOWS_BD3_BIOS_ONLY.bat)（仅刷后 8MB BIOS 区，不动原厂 IFD/ME，自带硬件预检、自动备份与 `fc /b` 回读校验），最安全也最方便回退；如确需写入完整 16MB 镜像再使用 [`FLASH_WINDOWS_BD3_FULL.bat`](FLASH_WINDOWS_BD3_FULL.bat)。

---

## 🚀 三步刷写与上手

### 第一步：备份并刷入固件

1. **Windows 方式（推荐仅刷 8MB）**：将 `Huananzhi-X99-BD3` 放到**纯英文短路径**（例如 `D:\BD3\`），右键 [`FLASH_WINDOWS_BD3_BIOS_ONLY.bat`](FLASH_WINDOWS_BD3_BIOS_ONLY.bat) → **以管理员身份运行**，按提示选择 `[1]`（甜点默认版）或 `[2]`（原版默认版），FPT 工具提示确认时按 `Y`。
   - 脚本会自动备份当前 8MB BIOS 为 `BACKUP_BIOS_PRE_BD3.BIN` 后写入 `BD3ZH_8M.bin`（或 `_DEF_8M.bin`）并执行 `fc /b` 回读校验。
   - 如确需刷写完整 16MB 镜像，可运行 [`FLASH_WINDOWS_BD3_FULL.bat`](FLASH_WINDOWS_BD3_FULL.bat)（刷入 `BD3ZH.ROM`）；DOS 下可引导至 FreeDOS 运行 `X_BD3.bat` 并按 `Y`。

### 第二步：清 CMOS 并按需调节参数

1. 刷写完成后重启并清 CMOS，或进 BIOS 按 **`F3`** 加载优化默认值并按 **`F4`** 保存重启。
2. 此时超频总开关、原生 Resizable BAR（`Above 4G` + `Re-Size BAR`）、纯 UEFI 与 C2 封装限制均已默认生效，默认负压 `0 mV` 零风险起步。如需调压降温和限频，请进入 **`Intel 平台设置 → 超频设置`** 参考下表：

| 菜单位置（`Intel 平台设置 → 超频设置`） | 推荐设置 | 作用说明（大白话） |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | `0` 自动解锁全核最高睿频；长时满载降温可按需手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / `[-]` | 建议从 `-50 mV` 起步烤机测试（`5 mV` 步进） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / `[-]` | 避免缓存降压过深报 WHEA（`5 mV` 步进） |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / `[-]` | 运行前先探测 `0x80000310`，零售步进屏蔽 Domain 3 时自动安全跳过 |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **调压务必确认符号：`偏移符号` 必须为 `[-]`（负压降压）！**  
> 本版 SnowMod v5 支持 `5–110 mV`（`5 mV` 步进），禁止 `[+]` 正压超压；若 `偏移符号` 选为 `[+]` 将被直接跳过不生效。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第三步：开启 Win11 微码安全旁路

1. 进入 Windows 后，右键以管理员身份运行 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) 并按 `Y` 启用微软签名微码旁路（**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win11 24H2/25H2 会陷入开机蓝屏修复循环）。
2. 本版采用原生 `PciBus` Resizable BAR，**无需运行 `ReBarState.exe`**，重启系统后用 GPU-Z 与 HWiNFO 验证即可。

---

## ❓ 常见问题与回退

**Q：刷完后黑屏、进不了 BIOS 或老显卡无显示怎么办？**  
A：甜点版默认关闭了 CSM（纯 UEFI）。如果你使用的是不支持 UEFI GOP 的老旧亮机卡，请在刷写脚本中选择 `[2]` 原版默认版（`BD3ZH_DEF_8M.bin`），或更换支持 UEFI 的显卡进入 BIOS 开启 CSM。

**Q：系统里 GPU-Z 显示 `Resizable BAR` 仍是 `Disabled` 怎么排查？**  
A：请依次检查：
1. 刷完后是否已清 CMOS 或按 `F3` 加载优化默认值并按 `F4` 保存；
2. BIOS 中 `Above 4G` 和 `Re-Size BAR` 是否均已启用、且 `CSM` 为关闭（本版无需运行 `ReBarState.exe`）；
3. 系统盘是否为 GPT 分区 + UEFI 模式启动，以及显卡硬件和驱动是否支持 ReBAR。

**Q：怎么回退到刷机前或官方原厂底包？**  
A：
- **回退到刷机前的 BIOS**：以管理员身份在套件目录打开终端，执行以下命令刷回刷机前自动生成的 8MB 备份：
  ```bat
  fptw64.exe -f BACKUP_BIOS_PRE_BD3.BIN -bios
  ```
- **回退到官方原厂底包**：将本目录下的原厂 16MB 镜像 [`bak/X9BD3011.bin`](bak/X9BD3011.bin) 复制到当前目录并执行：
  ```bat
  fptw64.exe -f X9BD3011.bin
  ```
- **还原 Windows 原版微码**：运行 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) 并按 `R` 即可一键无损恢复。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于华南金牌 **X99-BD3 V1.35** 原厂 16 MB 固件 [`bak/X9BD3011.bin`](bak/X9BD3011.bin)（`$FID = X9BD3011`，BIOS 版本 `5.11` / 日期 `11/18/2023`，SMBIOS Type 2 保留原厂 `HUANANZHI / X99-BD3`）深度定制（已完成全部 FV/FFS 校验和、LZMA 回环、SimSun 16px 零缺字点阵、四重默认存储同步、原厂 IFD/ME 逐字节一致性校验与 `capstone` 反汇编审计）：

1. **原厂基底完整保留（IFD / ME / SMBIOS / 硬件驱动）**
   - `BD3ZH.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，IFD + Intel ME）与 [`bak/X9BD3011.bin`](bak/X9BD3011.bin) 逐字节一致；
   - 完整保留原厂 `DAF4BF89` SMBIOS Type 2 厂商/型号（`HUANANZHI / X99-BD3`），`SnowModBrandDxe` 仅在 `ReadyToBoot` 更新 BIOS Brand/Version（`SnowMod-X99BD3-135`）与 Type 2 Version（`V1.35 / SnowMod-135`）。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   - 完整汉化 `AMITSE`、`Setup` 与 `Platform` 核心交互菜单，注入 **915 字形**（103 半角 + 812 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中**。
3. **`A134C001` v5 全动态鸡血 + 三路负压 + PCU CSR RAPL 同步 + `PpmInitialize` 解耦**
   - 针对本板 `IntelSetup`（总长 **`0x17CB`**，`OverClocking Feature = 0x161E`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset = 0x1644`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset = 0x167F`）注入 `A134C001` v5 驱动（`DEPEX = VariableWriteArch AND CpuCsrAccess`）；
   - 支持 IA（`0x80000011`）、CLR（`0x80000211`）、SA（`0x80000310` 探测后写入 `0x80000311`）三路独立 `[-]` 负压（`5–110 mV`，`5 mV` 步进，禁 `+` 正压）；
   - `MSR 0x610` 采用 `IFR 用户优先 + 205W/230W 兜底 + 300W/350W 钳位`（禁设 `bit 63` Lock），并同步 RMW 写入 PCU CSR **`0x0A0040E8 / 0x0A0040EC`**（禁设 `bit 31` Lock），同时对 `PpmInitialize (3FFCAE95)` 打 3 处补丁解除 `MSR 0xCE[29]` 覆写与 `ExitPmAuth` 锁死（零售 `E5-2696 v3` 等 `MSR 0xCE[29] == 0` 的芯片长时功耗仍受 145W 熔丝上限约束）。
4. **隐藏超频菜单解锁（原厂已开放内存时序）**
   - 解除 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)` 与 `XE Ratio Limit (0x0381)` 的隐藏限制；本板原厂已开放 `Memory Timings & Voltage Override (0x0081)`，保持原生可达（`$SPF` 仅同步 18 项默认值，无需指针平移）。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插，保留 `MPDT`）**
   - 移除 `0x000306F2`，保留 `0x000306F1 (0x80000013)`、`0x000406F0 (0x00000014)` 与 **E5 v4 `0x000406F1 rev 0x0B000038`**（2019-06-18），同步维护 `FIT` 与 `MPDT`。
6. **原厂原生 `PciBus` Resizable BAR 开箱启用（路径 A）**
   - 保留原厂已具备 ExtCap `0x15` 的原生 `PciBus (3C1DE39F)`（零改动），已默认开启 `Above 4G` / `Re-Size BAR Support` 并禁用 `CSM`。
7. **四重默认存储全同步**
   - 默认配置：`OverClocking Feature = Enabled`、`Overclocking Lock = Disabled`、`Above 4G = Enabled`、`Re-Size BAR = Enabled`、`CSM = Disabled`、`S3 = Disabled`、`CPU C State = Enabled`、`Package C State limit = C2`、`CPU C3/C6 = Disabled`、`Bi-directional PROCHOT# = Enabled`、`MemTest = Disabled`。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

> **`bak/` 文件夹说明**：本目录 [`bak/X9BD3011.bin`](bak/X9BD3011.bin) 即为本次魔改作为基底的原厂 16 MB BIOS 镜像，供前 8 MB IFD/ME 一致性对比与原厂回退使用。

```text
Huananzhi-X99-BD3/
├─ BD3ZH_8M.bin                        # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ BD3ZH_DEF_8M.bin                    # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ BD3ZH.ROM                           # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ BD3ZH_DEF.ROM                       # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_BD3_BIOS_ONLY.bat     # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_BD3_FULL.bat          # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_BD3.bat / X_BD3_NOBACKUP.bat      # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat           # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                           # 本说明文档
└─ bak/
   └─ X9BD3011.bin                     # 原厂 16MB 底包
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`BD3ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `adb635e4a0771ab589f18bdda32c92b0` | `a435d90ffd016d852256346ea516c6f9f8937085bbd2a736f61c21b6a57f87e1` |
| **`BD3ZH_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `5785cbb58cb751d2ef903d5040d70ee1` | `7000669e7e0cba6fafd61177e4689e6ebe1f7a25effae51089526ec15bb329b5` |
| **`BD3ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `423f48139479d3091a9957cdf6b3bcd3` | `eb979edea37a6ec2b7860b627e35a5ec27485ece64d4e55e3cd22425d24ed266` |
| **`BD3ZH_DEF.ROM`** | `16,777,216` | 原版默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `0db96b65f4a183da62378f94c233c83b` | `5cf632ae27ab0eb6bf1c912cbfcc73870d4d0ec8898ab1159b5098c04edcec68` |
| [`bak/X9BD3011.bin`](bak/X9BD3011.bin) | `16,777,216` | 原厂 16MB 底包 | `87167ba6dc10efe86b1a1849b73b8109` | `8b652b6a9a7bc23b8cfbd6473472b52a1a107554aea4216c45a30aba1f7731c9` |

</details>
