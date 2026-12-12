# 昂迅 X99-2D3 V1.02（定制版 BIOS）

> **适用主板**：昂迅 X99-2D3 V1.02（16 MB SPI Flash） ｜ **验证状态**：⚠️ 暂未实机测试
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.02/X99-2D3-flash-kit.zip)

基于昂迅官网最新 **X99-2D3 V1.02** 官方 BIOS [`bak/X92D3006.bin`](bak/X92D3006.bin)（`2026-07-08`），按 [X99-TF V3R 魔改版](../Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md) 体系深度定制，完整保留原厂 IFD/ME、硬件配置、开机 LOGO 与 TPM 1.2/2.0 协议栈，为单路 X99-2D3 提供开箱即用的汉化界面、全核鸡血、IA/CLR/SA 三路独立降压与原生 ReBAR。

---

## ✨ 刷完能带来什么？

- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；嵌入同源 `SimSun 16px` 点阵字库，经校验 0 缺字、0 空白点阵。
- **E5 v3 全核鸡血 + IA/CLR/SA 三路独立负压**：内置 `A134C001` v5 全动态引擎（配合 `PpmInitialize` 3 点安全补丁防止锁死功耗墙与倍频），默认开启总开关；插 E5 v3 自动解锁全核最高睿频，核心（IA）、环形总线（CLR）与非核心/系统代理（SA）可独立设定负压（`5–110 mV`），插 E5 v4 则自动跳过倍频解锁并保留动态调压。
- **官方原生 Resizable BAR**：原厂 `PciBus` 已原生支持 ReBAR，固件内默认启用 `Above 4G` 与 `Resizable BAR` 并关闭 `CSM`，无需运行 `ReBarState.exe`，清 CMOS 后依然有效。
- **开箱即用稳定性调优**：默认开启超频总开关、默认负压 `0 mV` 零风险起步，封装 C 状态默认设为 `C2` 并关闭 `C3/C6` 防止低负载掉压冻屏，同时解锁隐藏超频与内存菜单；另附原版默认版镜像兼容无 GOP 老显卡。
- **Win11 24H2/25H2 微码安全旁路**：配套 `WIN11_MCUPDATE_TOGGLE.bat`，采用微软原厂 WHQL 签名文件占位替代，避免直接删文件引发的开机修复循环。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **核对主板型号与测试状态**：请务必确认主板为 **昂迅 X99-2D3 V1.02（16 MB SPI Flash）** 后再刷写。本版本已完成容器、PE、IFR 与字库校验，但**暂未在真实主板上实机测试**，请务必先做好备份再动手。
> 2. **刷机时按显卡选择 `[1]` 或 `[2]`**：运行刷写脚本时会提示二选一——主流支持 UEFI GOP 的显卡 + GPT 系统盘请选 **`[1]` 甜点默认版**（`2D3ZH_8M.bin`，默认关 CSM、直接开原生 ReBAR）；若使用老显卡、矿卡、无 GOP 显卡或不确定兼容性，请先选 **`[2]` 原版默认版**（`2D3ZH_DEF_8M.bin`，保留全部魔改功能但保持原厂默认开启 CSM，确保先安全点亮画面）。
> 3. **优先仅刷 8 MB BIOS 区**：推荐优先运行 **`FLASH_WINDOWS_2D3_BIOS_ONLY.bat`**（自动备份原片至 `BACKUP_BIOS_PRE_2D3.BIN`），不动主板原厂 IFD/ME 与网卡 MAC，风险更低、也方便随时回退。

---

## 🚀 三步刷写与上手

### 第 1 步：一键刷入（Windows）

1. 将解压后的 `Angxun-X99-2D3-V1.02` 文件夹放到**纯英文短路径**下（例如 `D:\2D3\`）。
2. 右键 **`FLASH_WINDOWS_2D3_BIOS_ONLY.bat`** → **以管理员身份运行**（脚本会自动备份 `BACKUP_BIOS_PRE_2D3.BIN`）。
3. 按提示输入 **`1`**（甜点默认版 `2D3ZH_8M.bin`）或 **`2`**（原版默认版 `2D3ZH_DEF_8M.bin`），FPT 提示确认时按 **`Y`** 等待完成即可。

> **备用方式**：如需写入完整 16 MB 镜像，可运行 **`FLASH_WINDOWS_2D3_FULL.bat`** 刷入 `2D3ZH.ROM`；DOS 下可将文件复制到 FreeDOS U 盘根目录后运行 **`X_2D3.bat`** 并按 `Y`。

### 第 2 步：清 CMOS & 按需调降压

1. 刷写完成后关机断电清一次 CMOS，或重启进 BIOS 加载 **优化默认值（Load Optimized Defaults）** 并保存重启。
2. 此时 `超频功能总开关`、`大于 4G 地址解码`、`Resizable BAR 支持`、`CSM 关闭`、`封装 C2 限制 / C3 关闭 / C6 关闭` 均已默认生效，默认负压为 `0 mV`（可先稳妥进入系统后再微调）。
3. 按需进入 **`Intel 平台设置 → 超频设置`** 调整降压与倍频：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 说明 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关；设为 `禁用` 可一键跳过全部修改 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或 `36` | `0` 自动解锁全核最高睿频；长时满载降温可按需手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / **`[-]`** | 建议从 `-50 mV` 起步做烤机稳定性测试（有效范围 `5–110 mV`，`5 mV` 步进） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` 或 `29`（默认 `0` = 自动上限） | 高负载下退 1~2 档可显著提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / **`[-]`** | 建议避免缓存降压过深报 WHEA（有效范围 `5–110 mV`，`5 mV` 步进） |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / **`[-]`** | 运行前自动探测 `0x80000310`，若零售步进屏蔽则安全跳过（`5–110 mV`） |
| `CPU C 状态控制 → 封装 C 状态限制 / CPU C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> 调节电压时，**`偏移符号` 必须选择 `[-]`**！本固件仅处理负压，选 `[+]` 会被直接忽略（不会加压，也不会生效）。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第 3 步：开启 Win11 微码开关（仅 E5 v3 鸡血需要）

> 若你使用的是 **E5 v4 处理器**，无需运行微码旁路脚本，可跳过此步直接进系统验证。

1. 进入 Windows 后，右键以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`**，按 **`Y`** 启用微软签名微码旁路（**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**）。
2. 重启电脑，打开 **HWiNFO / CPU-Z / GPU-Z** 确认全核睿频、IA/CLR/SA 负压与 Resizable BAR 均已生效（无需运行 `ReBarState.exe`）。

---

## ❓ 常见问题与回退

- **Q：刷完后黑屏、进不去系统或一直进 BIOS 怎么办？**
  - 请先关机断电清一次 CMOS。
  - 若使用老显卡 / 矿卡 / 无 GOP 显卡导致关 CSM 后黑屏，请重刷并选择 **`[2]` 原版默认版**（`2D3ZH_DEF_8M.bin`），它默认保持 CSM 开启以便安全亮机。
  - 若进不了 Windows 而是回到 BIOS，通常是因为原系统盘为 **MBR 分区**而甜点版默认关闭了 CSM：可在 BIOS 中临时重新开启 CSM，或将系统盘无损转为 GPT 分区。
- **Q：进系统后 GPU-Z 里 Resizable BAR 仍然显示 `Disabled` 怎么办？**
  - 请确认显卡与驱动支持 ReBAR（如 RTX 30/40、RX 6000/7000、Intel Arc 等），且系统为纯 UEFI 引导（`CSM` 已关闭、系统盘为 GPT 分区）。
  - 检查 BIOS 中 `大于 4G 地址解码` 与 `Resizable BAR 支持` 均为 `启用`；本版为原生 ReBAR，无需且不要再运行 `ReBarState.exe`。
- **Q：怎么回退到刷机前或官方原厂底包？**
  - **回退到刷机前备份（推荐）**：以管理员身份打开命令行进入套件目录，使用自动生成的备份文件执行 `fptw64.exe -f BACKUP_BIOS_PRE_2D3.BIN -bios`。
  - **回退到官方原厂底包**：将 [`bak/X92D3006.bin`](bak/X92D3006.bin) 复制到套件根目录并执行 `fptw64.exe -f X92D3006.bin`。
  - **还原 Win11 原版 Intel 微码**：再次运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 **`R`** 即可一键无损恢复。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于昂迅官网最新 **X99-2D3 V1.02** 官方 BIOS `X92D3006.bin`（`X99-2D3V1.02_TPM_006_LOW_SCORE_2026-7-8`，`$FID = X92D3006`，SMBIOS `INTEL / X99-2D3 / V1.02 / MB-202607082026`，构建日期 `07/08/2026`，来源：<http://angxunmb.com/web/userfiles/download/X99-2D3V1.02_TPM_006_LOW_SCORE_2026-7-8.rar>），按 [X99-TF V3R 魔改版](../Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md) 体系深度定制，完整保留原厂 IFD/ME、SMBIOS/DMI、开机 LOGO、TPM 1.2/2.0 协议栈及原生 `PciBus` Resizable BAR。

1. **原厂基底 + 完整保留硬件配置与 DMI/IFD/ME**：
   - `2D3ZH.ROM` 前 8 MB（Flash Descriptor / IFD + Intel ME）与官网原版 `X92D3006.bin` 逐字节一致；
   - 后 8 MB BIOS 区完整保留原厂 `DAF4BF89` SMBIOS 静态数据（`INTEL / X99-2D3 / V1.02 / MB-202607082026`）、`Logo.bmp`、TPM 1.2 / 2.0 协议栈、主板 PCIe/内存硬件默认配置及全部原厂 UEFI 驱动，并随附官方原版 `fparts.txt`。
2. **中英对照与批注菜单 + 同源 16px 点阵字库**：
   - 基于原厂英文 `AMITSE`（169 条）、`Setup`（975 条）与 `Platform`（5,721 条）完整汉化，右栏帮助首行置顶 `[Original English Name]` 英文原名对照，并在关键超频、调压、C-State、Above 4G、ReBAR 与 CSM 选项中补充 `[本固件]` 实际生效说明；
   - 在保留原厂 `AMITSE` 执行代码的前提下嵌入同源 `SimSun 16px` 1bpp 点阵字库（`103` 窄 + `814` 宽，共 `917` 字形），经校验覆盖全部 3 个模块全部词条，**全固件 0 缺字**。
3. **`A134C001` v5 全动态菜单联动鸡血与 IA/CLR/SA 三路独立负压引擎**：
   - 精准匹配 X99-2D3 专属 `IntelSetup` 结构体（`DataSize = 0x17EC`、`OverClocking Feature = 0x163F`、`PL1/PL2 = 0x13D6/0x13DD`、`Core Max OC Ratio = 0x1661`、`Core Voltage Offset = 0x1665/0x1667`、`CLR Max OC Ratio = 0x169C`、`CLR Voltage Offset = 0x16A0/0x16A2`、`SA Voltage Offset = 0x16A5/0x16A7`、`CLR Min Ratio = 0x17C8`），注入至 `FV_MAIN`（GUID `A134C001-0001-4C34-9A00-000000000001`，完整保留原厂未改动的 `PpmInitialize`）；
   - **总闸门**：绑定 `超频功能总开关`（`OverClocking Feature`，`0x163F`，已默认 `启用`），设为 `禁用` 即可一键跳过全部调压与鸡血修改；
   - **IA / CLR / SA 三路独立负压**：动态读取核心、环形总线与 SA 偏移设置，独立写入 `MSR 0x150` Plane 0 / Plane 2 / Plane 3（Domain 3 先以 `0x80000310` 探测再写 `0x80000311`，仅处理 `[-]` 负偏移 `5–110 mV`，`5 mV` 步进，默认 `0 mV` 零风险）；
   - **SDM 标准硬件自检**：严格按 `wrmsr(0x8B, 0) → cpuid(1) → rdmsr(0x8B)` 检测，仅当 `CPUID == 0x306F2` 且 `MSR 0x8B == 0` 时执行 Haswell-EP 全核睿频解锁；更换 E5 v4 等带微码 CPU 时自动跳过倍频解锁，仅保留动态调压；
   - **全核与 Ring 倍频联动 + IFR PL1/PL2 & PCU CSR 功耗墙同步 (`MSR 0x610` + `0x0A0040E8/EC`)**：自动识别硬件熔丝最高单核睿频与最大 Ring 倍频，支持 `Core Max OC Ratio` / `CLR Max OC Ratio` / `CLR Min Ratio` 动态联动；读取 IFR PL1/PL2（`0`/未启用回退 `205W / 230W`）同步写入 `MSR 0x610`（RMW，不置 Lock 位）与 PCU CSR `0x0A0040E8/EC`；最后置位 `MSR 0x194` bit 20 (`OC_LOCK`)。
4. **解锁隐藏超频与内存菜单（`Platform` IFR）**：
   - 解除 Xeon E5 非 K 处理器下对 **`超频设置`（`OverClocking Feature`，Form `0x03F0`）** 的 `SUPPRESS_IF` 隐藏限制，确保至强处理器可直接进入核心/环形总线倍频与调压菜单；
   - 同步解除 **`页面策略 / 内存训练`（`Page Policy / Memory Training`）** 与 **`XE 倍频限制`（`XE Ratio Limit`）** 的隐藏限制。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插）**：
   - 从 `FV_BB` 微码区（`17088572`）与 FIT 表（`0xFFD90000`）中**仅彻底移除 `0x000306F2` rev `0x0000003D`**（Haswell-EP 正式版微码），完整保留 `0x000306F1`（`0x80000013`）、`0x000406F0`（`0x00000014`）、**`0x000406F1` rev `0x0B000038`（Broadwell-EP E5 v4 正式版）** 及 `MPDT` 尾表。
6. **官方原生 Resizable BAR（免 `ReBarDxe` 与 `ReBarState.exe`）**：
   - 经逐字节比对核验，原厂 `PciBus`（`3C1DE39F`，MD5 `ba7f04274d6e581953dca896c52339bb`）与 `X99-XD3` 同源，原生内置 PCIe Extended Capability `0x15` Resizable BAR 引擎（联动 `Setup[0x0048] Above 4G Decoding` 与 `Setup[0x0049] Re-Size BAR Support`）；
   - 已将 `大于 4G 地址解码`、`Resizable BAR 支持` 默认设为 **`启用`**、`CSM 兼容支持` 默认设为 **`禁用`**，清 CMOS 后开箱生效，**无需再运行 `ReBarState.exe`**。
7. **四处开箱即用默认值全同步**（`FV_NVRAM (StdDefaults)`、`9221315B`、`FE612B72 ($SPF)` 及 `Setup`/`Platform` IFR）：
   - `OverClocking Feature = Enabled`（`0x163F = 1`）、`Overclocking Lock = Disable`（`0x13FD = 1`）
   - `CPU C State = Enable`（`0x0069 = 1`）、`Package C State limit = C2 state`（`0x006C = 1`）、`CPU C3 report = Disable`（`0x006D = 0`）、`CPU C6 report = Disable`（`0x006E = 0`）
   - `Above 4G Decoding = Enabled`（`0x0048 = 1`）、`Re-Size BAR Support = Enabled`（`0x0049 = 1`）、`CSM Support = Disabled`（`0x0075 = 0`）
   - `ACPI Sleep State (S3) = Disabled`（`0x002A = 0`）
8. **原版默认版（`2D3ZH_DEF_8M.bin` / `2D3ZH_DEF.ROM`）**：
   - 完整保留全部魔改功能（中英对照与批注界面 + SimSun 16px 字库、`A134C001`/双路调压、微码精简、原生 ReBAR、隐藏菜单解锁与品牌印记），同时将四重默认存储**全量恢复为原厂默认设置**（默认开启 CSM、关闭 Above 4G/ReBAR 等），专为**关闭 CSM 后无法显示的老显卡 / 无 GOP 显卡**提供开箱兼容。
9. **Windows 11 24H2 / 25H2 微软签名级微码安全旁路 (`WIN11_MCUPDATE_TOGGLE.bat`)**：
   - 原位使用微软原生 WHQL 签名的 `mcupdate_AuthenticAMD.dll` 占位替代 `mcupdate_GenuineIntel.dll`（自动双备份并恢复 `TrustedInstaller` 权限），避免直接删/改名导致的开机修复循环。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Angxun-X99-2D3-V1.02/
├─ 2D3ZH_8M.bin                      # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ 2D3ZH_DEF_8M.bin                  # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ 2D3ZH.ROM                         # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ 2D3ZH_DEF.ROM                     # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_2D3_BIOS_ONLY.bat   # Windows 首选：自动提权 + 备份 + 仅刷 8MB BIOS 区
├─ FLASH_WINDOWS_2D3_FULL.bat        # Windows 备用：自动提权 + 备份 + 16MB 整片刷写
├─ X_2D3.bat / X_2D3_NOBACKUP.bat    # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat         # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                         # 本说明文档
└─ bak/
   └─ X92D3006.bin                   # 官方原厂 X99-2D3 V1.02 (2026-07-08) 底包备份（16MB）
```

| 文件 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`2D3ZH_8M.bin`** | 8,388,608 | `dec3cba2cb1331a1c18238d619685915` | `b94ee8d7caed2046f4db6ab0bfcd0b51d572ec590eb76f767642808b4e0d5eca` |
| **`2D3ZH_DEF_8M.bin`** | 8,388,608 | `ee99ff1c44d8e2339572a6825922dc53` | `b56f1fda3d80b651dabacc5e3744fde09c705c94fac1ab5eff0f683ff15fe1cc` |
| **`2D3ZH.ROM`** | 16,777,216 | `0e768c355fe002d9f05a30d401df0828` | `eb5058dfd26a4f9c7048e11cab72178cda850088433c6b7ce7f78436382ffcc7` |
| **`2D3ZH_DEF.ROM`** | 16,777,216 | `9d10a3fe0736dbb7e5796f6cb44943e7` | `bfdac07d3f2122401b5a1e85ef6b15ecffdfd671784c80ebe6eea86fe574bb46` |
| [`bak/X92D3006.bin`](bak/X92D3006.bin) | 16,777,216 | `0671b228dbb6f59eef0e6c5ddfbc4b67` | `064491b0ea9a2d800861f9d04fa54afbb147660ad551958005adb53646d49f7d` |

</details>
