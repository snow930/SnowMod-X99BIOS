# 华南金牌 X99-F8 V5.0（定制版 BIOS）

> **适用主板**：华南金牌 **X99-F8 V5.0**（单路 LGA2011-3，16MB SPI 芯片，`$FID = G3X99916`）｜**验证状态**：⚠️ 暂未实机测试  
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8-V5.0/X99-F8-V5.0-flash-kit.zip)

基于华南金牌 **X99-F8 V5.0** 原厂 16MB 固件 [`bak/99F8V50.bin`](bak/99F8V50.bin) 深度定制，完整保留原厂 IFD/ME 与硬件驱动。刷入后即可直接获得**中英对照与批注菜单、E5 v3 动态鸡血 + 三路独立降压、原生 ReBAR 与开箱稳定性优化**，无需外挂 EFI 驱动。

---

## ✨ 刷完能带来什么？

* **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置 `SimSun 16px` 点阵字库，全固件 0 缺字。
* **E5 v3 全核鸡血 + 三路独立降压**：免外挂驱动，内置 `A134C001` v5 引擎，直接在 BIOS 中调节核心（IA）、缓存（CLR）、非核心（SA）负压（`5–110 mV`）与倍频，默认 `0 mV` 稳妥起步；插 E5 v4 也可直插使用并支持动态调压。
* **自带原生 ReBAR（免工具）**：从同源 `TF V3R` 移植原生 `PciBus` 并绑定 `大于 4G 地址解码`，清 CMOS 后开箱生效，**不需要再运行 `ReBarState.exe`**。
* **开箱稳定性优化 + SnowMod 品牌定制**：默认调优 C-State（C2 封装限制、关闭 C3/C6）、关闭 PCIe ASPM/L1 节能与 MemTest 快速开机，并替换 `1200×900` 线性灰度开机 Logo。
* **配套 Win11 防蓝屏微码开关**：附带微软签名级微码旁路脚本，完美适配 Win11 24H2 / 25H2。

---

## ⚠️ 刷前必看（3 条红线）

> [!CAUTION]
> 1. **核对主板型号与未实测提示**：仅限 **华南金牌 X99-F8 V5.0**（16MB SPI Flash）使用，严禁跨型号混刷。本版所有容器、字库、默认值与反汇编审计均已通过，但**暂未实机测试**，首次刷写请务必保留备份。
> 2. **刷写前先选对版本（脚本会让你二选一）**：
>    * 选 **`[1]` 甜点默认版**（`F8ZH_V50_8M.bin`）：显卡支持纯 UEFI/GOP 且系统为 GPT 分区，选这个**开箱即开原生 ReBAR**。
>    * 选 **`[2]` 原版默认版**（`F8ZH_V50_DEF_8M.bin`）：**老显卡、矿卡、无 GOP 显卡，或不确定自己显卡/系统支不支持纯 UEFI**，强烈选这个！全部魔改功能都在，只是默认保留原厂 CSM 开启，**保证先安全亮机不黑屏**，进 BIOS 后再按需调整。
> 3. **优先只刷 8MB BIOS 区**：使用 `FLASH_WINDOWS_F8V50_BIOS_ONLY.bat` 最安全，不动原机 ME 和网卡 MAC，且刷前会自动备份 `BACKUP_BIOS_PRE_F8V50.BIN`。

---

## 🚀 三步刷写与上手

### 第 1 步：一键刷入（Windows）
1. 下载并解压刷写套件到**纯英文短路径**（例如 `D:\F8V50\`，不要放桌面或带中文的文件夹）。
2. 右键 [`FLASH_WINDOWS_F8V50_BIOS_ONLY.bat`](FLASH_WINDOWS_F8V50_BIOS_ONLY.bat) → **以管理员身份运行**。
3. 按提示输入 **`1`**（甜点版）或 **`2`**（原版默认/老卡兼容版），遇到 FPT 确认提示按 **`Y`**。
   > 脚本会自动备份当前 BIOS 并进行回读比对校验。如需 16MB 整片刷写可用 `FLASH_WINDOWS_F8V50_FULL.bat`，DOS 下可用 `X_F8V50.bat`。

### 第 2 步：清 CMOS & 按需调降压
1. 刷完重启，进 BIOS 按 **`F3`** 加载优化默认值并按 **`F4`** 保存重启（或关机断电清 CMOS），确保原生 ReBAR 与新默认项生效。
2. 默认状态下，超频总开关与原生 ReBAR 已自动启用，电压偏移为 `0 mV`。如需降温/降功耗，进入 **`Intel 平台设置 → 超频设置`** 参考下表微调：

| 设置项（路径：`Intel 平台设置 → 超频设置`） | 新手建议值 | 白话说明 |
| :--- | :--- | :--- |
| `超频功能总开关` | `启用`（已默认） | 设为“禁用”可一键跳过所有鸡血与降压 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血） | `0` 自动解锁最高全核睿频；长时满载想降温可手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `40` ~ `50` / **`[-]`** | 建议从 `-40 ~ -50 mV` 起步烤机测试（`5 mV` 步进，上限 `110 mV`） |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / **`[-]`** | 建议从 `-35 mV` 起步，避免缓存降压过深报 WHEA |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / **`[-]`** | 可选；若零售 CPU 不支持 Domain 3 会自动安全跳过 |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **调压符号必须是 `[-]`（负压）**！填 `[+]` 正数无效（引擎只处理负压，正值会被直接忽略）。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第 3 步：开启 Win11 微码开关（仅 E5 v3 鸡血需要）
1. 进入 Windows 后，右键以管理员身份运行 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat)，按 **`Y`** 启用微软签名微码旁路（日后想还原官方微码，再运行一次按 **`R`** 即可）。
   > **切勿手动直接删除** `System32\mcupdate_GenuineIntel.dll`，Win11 24H2/25H2 会触发蓝屏修复循环！
2. **重启电脑**，打开 **GPU-Z / CPU-Z / HWiNFO** 即可确认全核睿频、三路负压与 Resizable BAR 已生效（**全程无需运行 `ReBarState.exe`**）。

---

## ❓ 常见问题与回退

* **Q：刷完开机黑屏 / 进不去系统怎么办？**
  * 多半是老显卡/矿卡不支持关闭 CSM，或系统盘为 MBR 传统引导。先断电清 CMOS；若仍黑屏，换支持 UEFI 的显卡亮机后改刷 **`_DEF` 原版默认版**，或在 BIOS 中重新开启 `CSM 支持`。
* **Q：为什么 BIOS 里“大于 4G 地址解码”下面没有独立的 ReBAR 开关？**
  * **这是正常设计**。本板原生 `PciBus` 将 ReBAR 直接绑定到 `大于 4G 地址解码 (Above 4G Decoding)`（已默认启用），无需单独二级开关。
* **Q：GPU-Z 显示 Resizable BAR 是 Disabled 怎么办？**
  * 点开 GPU-Z 的 `Resizable BAR` 按钮查看哪一项为 `No`。常见原因：① 显卡本身不支持（如 RTX 20 系及更老 N 卡、矿卡）；② 手动开启了 CSM；③ 系统为 MBR 而非 GPT 纯 UEFI 引导。
* **Q：怎么回退到刷机前或官方原厂 BIOS？**
  * **方式 1（最推荐，退回你刷机前的状态）**：以管理员身份打开命令行进入刷写目录，运行 `fptw64.exe -f BACKUP_BIOS_PRE_F8V50.BIN -bios`（脚本刷写前自动生成的 8MB 备份）。
  * **方式 2（退回华南官方原厂 BIOS）**：下载仓库留存的原厂底包 [`99F8V50.bin`](bak/99F8V50.bin) 放到刷写目录，以管理员身份运行 `fptw64.exe -f 99F8V50.bin` 整片刷回即可。
  * **还原 Win11 官方微码**：再次运行 `WIN11_MCUPDATE_TOGGLE.bat` 按 **`R`** 即可无损恢复。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情（SnowMod v5 / 原生 PciBus / 默认值同步）</summary>

1. **原厂基底与品牌印记（IFD / ME / SMBIOS / Logo）**
   * `F8ZH_V50.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，IFD + Intel ME）与 [`bak/99F8V50.bin`](bak/99F8V50.bin) 逐字节一致（`[:0x800000]` SHA-256 = `8cd381afd7f950487aa63fe9ede608f3c95430ae275e73352e274571a5cd425a`）；
   * `AMITSE.efi` 顶底栏更新为 `SnowMod-X99BIOS`（重算 PE CheckSum 并保留 `%04x` / `%x.%02x.%04x`）；开机 Logo (`7BB28B99`) 替换为 `1200×900 8bpp` 线性灰度 SnowMod Logo；
   * `SnowModBrandDxe` (`5A90D301`) 在 `ReadyToBoot` 更新 Type 0（`SnowMod-X99BIOS (AMI)` / `SnowMod-X99F8-V50` / `12/05/2026`）、Type 1（`X99-F8 (SnowMod-X99BIOS)`）、Type 2 Version（`V5.0 / SnowMod-X99F8-V50`）与首条 Type 11 OEM 串，**完整保留 Type 2 原厂厂商与型号（`HUANANZHI / X99-F8 GAMING`）**。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   * 左栏精简中文，右栏帮助首行保留 `[Original English]`；`Setup` 左栏 `542` / 帮助 `127`、`Platform` 左栏 `4035` / 帮助 `862`、`AMITSE` `139` 条全部汉化；
   * 从零构建 **906 字形**（103 半角 + 803 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中、格式符 100% 一致**。
3. **`A134C001` v5 全动态鸡血 + 三路负压 + PCU CSR RAPL 同步 + `PpmInitialize` 解耦**
   * 针对本板 `IntelSetup`（总长 **`0x17CB`**，`OverClocking Feature = 0x161E`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset/Prefix = 0x1644/0x1646`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset/Prefix = 0x167F/0x1681`、`CLR Min Ratio = 0x17A7`、`Uncore(SA) Voltage Offset/Prefix = 0x1684/0x1686`、`PL1 = 0x13B5`、`PL2 = 0x13BC`）注入单路 `A134C001` v5 驱动（`DEPEX = 665E3FF6... AND 0067835F...`）；
   * 支持 IA（`0x80000011`）、CLR（`0x80000211`）、SA（`0x80000310` 探测后写 `0x80000311`）三路独立 `[-]` 负压（`5–110 mV`，`5 mV` 步进，禁 `+` 正压），写前后轮询 `MSR 0x150[63] RUN_BUSY`；
   * `MSR 0x610` 采用 `IFR 用户优先 + 205W/230W 兜底 + 300W/350W 钳位`（动态 `0x606[3:0]` 换算 + RMW 保留 `Tau/Clamp`，禁设 `bit 63` Lock，保证 `PL2 >= PL1`），同步 RMW 写入 PCU CSR **`0x0A0040E8 / 0x0A0040EC`**（禁设 `bit 31` Lock）；
   * `PpmInitialize (3FFCAE95)` 完成三点补丁（`0x1F9B`/`0x2FFF`/`0x32C6`），解除 `MSR 0xCE[29]` 覆写与 `ExitPmAuth` 锁死（零售 `E5-2696 v3` 等 `MSR 0xCE[29]==0` 芯片仍受 `pcode` 145W 物理熔丝约束，`[待实机验证]`）。
4. **隐藏超频菜单解锁（原厂已开放内存时序）**
   * 解锁 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)`、`XE Ratio Limit (0x0381)` 等隐藏限制；
   * 原厂 `Memory Timings & Voltage Override (0x0081)` 已开放，未插入 15 字节 `EFI_IFR_REF`，`$SPF (FE612B72)` 仅同步 18 项默认值而无需指针平移。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4，保留 `MPDT`）**
   * 移除 `0x000306F2 rev 0x3D`，保留 `0x0306F1 (0x80000013)`、`0x0406F0 (0x00000014)` 与 **E5 v4 `0x0406F1 rev 0x0B000038`**，`MPDT` 完整保留并同步维护 `FIT`（保持 `C_V=0`）。
6. **原生 `PciBus` Resizable BAR 开箱启用（路径 B：同源移植与重定位）**
   * 从同源 `Huananzhi-X99-TF-V3.0-ReBAR-Native` 移植原生 ReBAR `PciBus (3C1DE39F)` 并重定位 `PE+0xE710: mov al, byte ptr [rsi + 0x1e]`，将 ReBAR 开关直接绑定至本板 `Above 4G Decoding (Setup+0x1E)`，默认开启且禁用 `CSM`，免 `ReBarState.exe`。
7. **四重默认存储全同步**
   * `FV[0] StdDefaults` + `9221315B` + `$SPF (FE612B72)` + `Setup/Platform IFR` 同步甜点配置：`OverClocking Feature = Enabled`、`Overclocking Lock = Disabled`（反向 `raw=1`）、`Above 4G = Enabled`、`CSM = Disabled`、`ACPI Sleep State = Suspend Disabled`、`Package C State limit = C2`、`CPU C3/C6 = Disabled`、`PCH DMI ASPM = Disabled`、`PCIe L1 Substates = Disabled`、`MemTest = Disabled`、`Command Timing = Auto`、`Bi-directional PROCHOT# = Enabled`、`IA/CLR/SA Offset Prefix = [-]`。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Huananzhi-X99-F8-V5.0/
├─ F8ZH_V50_8M.bin                      # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ F8ZH_V50_DEF_8M.bin                  # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ F8ZH_V50.ROM                         # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ F8ZH_V50_DEF.ROM                     # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_F8V50_BIOS_ONLY.bat    # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_F8V50_FULL.bat         # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_F8V50.bat / X_F8V50_NOBACKUP.bat   # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat            # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # 本说明文档
└─ bak/
   └─ 99F8V50.bin                       # 原厂 16MB 底包（$FID = G3X99916）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`F8ZH_V50_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `72e7724e51b57d909dfef23d93864ad4` | `dd44a3cb2a7de13dcc97615711bd4532612b42588d8635ad723d8fffd28d6c7a` |
| **`F8ZH_V50_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `7326500e194cef8dca634c2a9f7e1be5` | `72545ad72f488f0352853db5a2e377e93fc1d554b55324334c77c3214f426db7` |
| **`F8ZH_V50.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `1ad1fb57b7af93e5684c06d2795250c2` | `20a790cc752d18094f703916a32efa7344365670009d0a6efc89b361a442b02d` |
| **`F8ZH_V50_DEF.ROM`** | `16,777,216` | 原版默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `c9bd3dcb195e2f8ed44ab02be6d3211d` | `259653f5d65fef6c7e3828cf0aba3501423805350eb24555d176594cd0036e3f` |
| [`bak/99F8V50.bin`](bak/99F8V50.bin) | `16,777,216` | 原厂 16MB 底包（`G3X99916`） | `0779c56835c60a7ba796efcf933a6124` | `b4ff1c496cec146c2c1dfd191759e81f6c377eb6f4e904d7d098a2725f93c44f` |

</details>
