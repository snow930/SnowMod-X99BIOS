# 火神革命 X99-PF7（定制版 BIOS）

> **适用主板**：火神革命（HSGM）X99-PF7（单路 LGA2011-3，16 MB SPI Flash，`$FID = G3X99911`）
> **验证状态**：✅ 社区已实测
> **快速入口**：[📦 下载一键刷写套件 (X99-PF7-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-PF7-2021.06/X99-PF7-flash-kit.zip)

基于火神革命 X99-PF7 已汉化版固件 [`bak/火神革命X99_PF7_ZH_16M.rom`](bak/火神革命X99_PF7_ZH_16M.rom) 深度定制。**免去手动外挂 EFI 鸡血驱动的折腾**，刷完就能直接在中文 BIOS 里调核心/缓存降压与锁频，并同时提供 **ReBarDxe 版** 与 **免工具原生 ReBAR 版** 双版本可选。

## ✨ 刷完能带来什么？

- ⚡ **E5 v3 全核鸡血 + 核心/缓存独立降压**：内置 `A134C001` 全动态鸡血引擎，不用挂外置 EFI，进 BIOS 就能直接调核心（IA）和缓存（CLR）负压与全核倍频；同时保留 E5 v4 微码，换插 v4 处理器也能直接点亮。
- 🚀 **双 ReBAR 方案随心选（支持免工具原生版）**：提供 **`PF7ZH_NATIVE` 原生版**（推荐，清 CMOS 后自动开箱生效，不用额外运行工具）和 **`PF7ZH` ReBarDxe 版**（进 Windows 用 `ReBarState.exe` 输入 `32` 启用）。
- 🔓 **隐藏超频与内存菜单全开放**：直接解锁原本被隐藏的 `超频设置`、`页面策略 / 内存训练` 与 `XE 倍频限制` 菜单，调电压、调倍频更直观。
- 🌐 **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；完整保留原厂中文界面、开机 Logo 与 `HSGM` 主板标识；全部字符 0 缺字。
- 🛡️ **开箱甜点调优 + Win11 微码安全旁路**：默认已开鸡血总开关、关 S3 睡眠、优化 C2 状态防掉压重启；配套 `WIN11_MCUPDATE_TOGGLE.bat` 一键安全旁路 Win11 24H2/25H2 系统微码，避免误删系统文件导致无法开机。

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **核对主板型号**：刷写有风险！请确认你的主板确认为 **火神革命（HSGM）X99-PF7（16 MB SPI Flash）**，不要跨型号盲刷；本版已通过社区实机反馈验证，但仍建议刷前备好稳定电源（UPS）并留意备份文件。
> 2. **认准 4 个固件版本怎么选**：运行刷写脚本时会出现 `[1]-[4]` 四个选项：
>    - **`[3]` 原生 ReBAR 甜点默认版（`PF7ZH_NATIVE_8M.bin`，现代显卡首选推荐）**：默认关闭 CSM、开启 Above 4G 与原生 ReBAR，清 CMOS 后**免运行 `ReBarState.exe`** 直接生效。
>    - **`[1]` ReBarDxe 甜点默认版（`PF7ZH_8M.bin`）**：沿用 `ReBarDxe` 方案，默认关闭 CSM，进系统后需运行一次 `ReBarState.exe` 输入 `32` 开启 ReBAR。
>    - **`[2]` / `[4]` 原版默认版（`*_DEF_*`，老显卡兼容）**：保留全部魔改功能与汉字菜单，仅把默认设置恢复为原厂默认（默认开启 CSM、关闭 Above 4G/ReBAR），**专为关闭 CSM 后黑屏的老显卡 / 无 GOP 显卡准备**。
> 3. **优先只刷 8 MB BIOS 区**：解压后请把文件夹放到**纯英文短路径**（例如 `C:\PF7\`），优先运行 **`FLASH_WINDOWS_PF7_BIOS_ONLY.bat`** 仅刷写 8 MB BIOS 区域——这样能完整保留你主板原机的 IFD/ME 与网卡 MAC 地址，风险最低。

## 🚀 三步刷写与上手

### 第一步：一键刷入 BIOS

1. 将下载的套件解压到纯英文短路径（例如 `C:\PF7\`，切勿放在中文桌面或带空格的长路径中）。
2. 右键 **`FLASH_WINDOWS_PF7_BIOS_ONLY.bat`** → 选择 **以管理员身份运行**。
3. 根据你的显卡和偏好输入编号（现代 UEFI 显卡推荐选 **`3`** 原生 ReBAR 甜点默认版，清 CMOS 免工具；老显卡防黑屏选 `4` 或 `2`），按提示确认后脚本会自动备份原 BIOS 到 `BACKUP_BIOS_PRE_PF7.BIN`；当 FPT 工具询问是否继续时按 **`Y`**。
4. 刷写完成后按提示重启电脑。（如确实需要整片 16 MB 刷写可用 `FLASH_WINDOWS_PF7_FULL.bat`，DOS 启动盘环境可用 `X_PF7.bat`。）

### 第二步：清 CMOS 与新手调压推荐

1. 刷完重启后，先**关机拔电清一次 CMOS**（或开机进 BIOS 按恢复默认设置 Load Optimized Defaults 并保存重启），让新固件默认值彻底生效。
2. 此时鸡血总开关、功耗墙放宽（默认 `PL1 = 220W / PL2 = 250W`）、C2 状态防掉压与 ReBAR（甜点版）均已生效，且默认降压为 `0 mV` 零风险。
3. 如需给 CPU 降压降温或自定义倍频，进入 BIOS：**`Intel 平台设置 → 超频设置`**：

| 设置项（`Intel 平台设置 → 超频设置`） | 怎么填（新手推荐） | 大白话说明 |
|---|---|---|
| `超频功能总开关` | `启用`（已默认开启） | 鸡血与调压总闸门，想完全关闭时改成禁用即可 |
| `核心最大超频倍频` | `0`（自动满血）或填目标倍频 | `0` 自动解锁全核最高睿频；想控温降噪可手动填 `12–45` |
| `核心电压偏移` / `偏移符号` | `50` ~ `65` / **`[-]`** | 从 `-50 mV` 起步烤机测试，每次以 `5 mV` 微调（支持 `-20 ~ -110 mV`） |
| `环形总线最大倍频` | `0`（自动 `30x`）或 `28 / 29` | 内存容量大、四通道满载时降 1~2 档可明显提升稳定性 |
| `环形总线电压偏移` / `偏移符号` | `35` ~ `45` / **`[-]`** | 缓存降压别太狠以免报 WHEA 蓝屏，支持 `-20 ~ -110 mV` |
| `封装 C 状态限制` / `CPU C6 报告` | `C2 状态` / `禁用`（已默认） | 防止大负压下待机或轻重负载切换瞬间黑屏重启 |

> [!WARNING]
> **降压时 `偏移符号` 必须选 `[-]`（负号）！** 选错符号会导致加压或设置无效，调完电压后请用烤机软件（如 AIDA64 / Prime95 / R23）测试稳定性，切勿一步拉太低。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第三步：开启 Win11 微码安全旁路与确认 ReBAR

1. 进入 Windows 后，双击运行套件目录里的 **`WIN11_MCUPDATE_TOGGLE.bat`**，按 **`Y`** 启用微软签名微码旁路（针对 Win11 24H2/25H2 会自动恢复微码导致鸡血失效的问题；**千万不要手动去 `System32` 里直接删 `mcupdate_GenuineIntel.dll`**，容易触发开机修复循环）。
2. **ReBAR 启用方式（按你第一步选的版本区分）**：
   - 如果你刷的是 **`PF7ZH_NATIVE_8M.bin` / `PF7ZH_NATIVE.ROM`**（选项 `[3]`/`[4]`，原生 PciBus 版）：**不用运行 `ReBarState.exe`**，清 CMOS 后直接生效（`PF7ZH_NATIVE_DEF*` 需手动进 BIOS 开 Above 4G 并关 CSM）。
   - 如果你刷的是 **`PF7ZH_8M.bin` / `PF7ZH.ROM`**（选项 `[1]`/`[2]`，ReBarDxe 版）：请右键以管理员身份运行 **`ReBarState.exe`**，输入 **`32`** 回车写入设置。
3. **重启电脑**，打开 HWiNFO / CPU-Z / GPU-Z 即可看到全核鸡血睿频、IA/CLR 负压与 Resizable BAR 状态全部生效。

## ❓ 常见问题与回退

**Q：刷完开不了机、卡自检或黑屏进不去 BIOS 怎么办？**
- 绝大多数黑屏是因为老显卡不支持纯 UEFI（关闭 CSM 后无输出）。请先尝试断电扣电池清 CMOS；若仍黑屏，用带 GOP 的新显卡或外接编程器改刷 **`[2]` / `[4]` 原版默认版（`PF7ZH_DEF_8M.bin` / `PF7ZH_NATIVE_DEF_8M.bin`）**，它会默认保持 CSM 开启，开箱即可点亮老显卡。

**Q：进系统后 GPU-Z 显示 Resizable BAR 还是 Disabled？**
- 先确认 BIOS 中 `大于 4G 地址解码` 已启用且 `CSM 兼容支持` 已禁用；如果刷的是 `PF7ZH_8M.bin`（选项 `[1]` ReBarDxe 版），清 CMOS 后状态变量会被重置，需要重新以管理员身份运行一次 **`ReBarState.exe`** 并输入 **`32`** 后重启（而 `PF7ZH_NATIVE_8M.bin` 原生版则无需此步）。

**Q：怎么回退到刷机前或官方原厂底包？**
1. **方式一（最推荐，还原刷机前备份）**：在纯英文目录中用管理员终端执行（还原刷写脚本自动保存的 8 MB 备份）：
   `fptw64.exe -f BACKUP_BIOS_PRE_PF7.BIN -bios`
2. **方式二（刷回原已汉化底包）**：将 [`bak/火神革命X99_PF7_ZH_16M.rom`](bak/火神革命X99_PF7_ZH_16M.rom) 复制到当前纯英文目录并重命名为 `PF7_ORIG.rom`，执行：
   `fptw64.exe -f PF7_ORIG.rom`
3. **还原 Win11 原版微码**：运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 **`R`** 即可一键无损恢复系统原版 Intel 微码。

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于已汉化版固件 `火神革命X99_PF7_ZH_16M.rom`（SMBIOS 标识 `HSGM`，AMI Aptio V `5.11`，`$FID = G3X99911`，构建日期 `06/28/2021`）按 [X99-TF V3R 魔改版](../Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md) 体系深度定制。

1. **原厂硬件区域零改动 + 完整保留原版中文界面与点阵字库**：
   - `PF7ZH.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，Flash Descriptor / IFD + Intel ME）与底包 `火神革命X99_PF7_ZH_16M.rom` 逐字节一致；
   - 完整保留底包 `DAF4BF89` SMBIOS (`HSGM`)、开机 Logo 及 `AMITSE` 16px 点阵字库（`905` 字形），并在关键超频/调压/C-State/ReBAR 选项的右栏帮助中补充 `[本固件]` 生效范围说明（经校验全部字符 **0 缺字**）；
   - 清理原实时转储底包中残留的脏 NVRAM（如他机 `MemoryConfig0..A` 内存训练数据与 `Boot0000..0004` 启动项），将 `FV[0]` 重置为纯净出厂 `StdDefaults`、`FV[1]` 置空，避免换机刷入后内存训练冲突。
2. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插）**：
   - 从 `FV_BB` 微码容器（`17088572`）与 FIT 表（`0xFFD90000`）中仅彻底移除 `0x306F2`（Haswell-EP 正式版 `rev 0x3D`），确保 Haswell-EP 上电保持 `MSR 0x8B = 0`；
   - 完整保留 `0x306F1`（`rev 0x80000013`）、`0x406F0`（`rev 0x14`）、**`0x406F1`（`rev 0x0B000038`，Broadwell-EP E5 v4 正式版）** 及 `MPDT` 尾表，支持直接插拔 E5 v4 处理器。
3. **`A134C001` 全动态菜单联动鸡血与 IA/CLR 独立负压引擎**：
   - 经逐项解析核验，PF7 的 `IntelSetup` 结构体（`GUID = EC87D643-EBA4-4BB5-A1E5-3F3E36B20DA9`，`DataSize = 0x17CB`）及全部 9 个关键字段偏移与 X99-TF V3.0 完全一致（`OverClocking Feature = 0x161E`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset = 0x1644/0x1646`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset = 0x167F/0x1681`、`CLR Min Ratio = 0x17A7`）；
   - **总闸门**：绑定 `超频功能总开关`（默认 `启用`），设为 `禁用` 即可一键跳过全部电压与鸡血修改；
   - **IA / CLR 独立负压**：动态读取核心/环形总线偏移设置，独立写入 `MSR 0x150` Plane 0 / Plane 2（支持 `-20 ~ -110 mV`，`5 mV` 步进，默认 `0 mV` 零风险）；
   - **SDM 标准硬件自检**：严格按 `wrmsr(0x8B, 0) → cpuid(1) → rdmsr(0x8B)` 检测，仅当 `CPUID == 0x306F2` 且 `MSR 0x8B == 0` 时执行全核睿频解锁；更换 E5 v4 等带微码 CPU 时自动跳过倍频解锁；
   - **全核倍频与 Ring/Uncore 动态联动**：`核心最大超频倍频` 默认 `0` 自动解锁至硬件最高单核睿频，手动填入 `12–45` 可精确限频并广播至 `MSR 0x1AD / 0x1AE / 0x1AF`；`环形总线最大/最小倍频` 动态写入 `MSR 0x620`；
   - **智能功耗墙放宽 (`MSR 0x610`)**：未锁定时自动将低于甜点线的默认 TDP 平滑放宽至 `PL1 = 220W / PL2 = 250W`，同时保留用户在 `SOCKET RAPL Config` 中设定的更高值或主动锁定限制；最后置位 `MSR 0x194` bit 20 (`OC_LOCK`)。
4. **解锁隐藏超频与内存菜单（`Platform` IFR）**：
   - 解除 Xeon E5 非 K 处理器下对 **`超频设置`（`OverClocking Feature`，Form `0x03F0`）** 的 `SUPPRESS_IF` 隐藏限制，使至强 CPU 可直接进入核心/环形总线倍频与调压菜单；
   - 同步解除 **`页面策略 / 内存训练`（`Page Policy / Memory Training`）** 与 **`XE 倍频限制`（`XE Ratio Limit`）** 的隐藏限制。
5. **Resizable BAR 支持（双版本可选）**：
   - **`PF7ZH.ROM` / `PF7ZH_8M.bin`（`ReBarDxe` + `ReBarState.exe` 版）**：保留原厂 `PciBus` 并注入 `ReBarDxe`（`A8EE1777-A4F5-4345-9DA4-13742084D31E`），进 Windows 运行随附的 `ReBarState.exe` 输入 `32` 即可启用 ReBAR；
   - **`PF7ZH_NATIVE.ROM` / `PF7ZH_NATIVE_8M.bin`（新增：原生 `PciBus` 版）**：移除 `ReBarDxe`，移植同源原生 ReBAR 版 `PciBus`（`3C1DE39F`）并将 ReBAR 绑定至 `大于 4G 地址解码`（`Setup[0x1E]`），默认已开启且禁用 `CSM`，**清 CMOS 后开箱自动生效，无需运行 `ReBarState.exe`**。
6. **四处开箱即用默认值全同步**（`FV[0]` 出厂 NVRAM、`9221315B`、`FE612B72 ($SPF)` 及 `Setup`/`Platform` IFR）：
   - `超频功能总开关 (OverClocking Feature) = 启用`（`IntelSetup+0x161E = 1`，默认负压 `0 mV` 零风险）
   - `超频锁定 (Overclocking Lock) = 禁用`（`IntelSetup+0x13DC = 1`）
   - `CPU C 状态 (CPU C State) = 启用`（`IntelSetup+0x0069 = 1`）
   - `封装 C 状态限制 (Package C State limit) = C2 状态`（`IntelSetup+0x006C = 1`）
   - `CPU C3 报告 / CPU C6 报告 = 禁用`（`IntelSetup+0x006D = 0`、`0x006E = 0`）
   - `大于 4G 地址解码 (Above 4G Decoding) = 启用`（`Setup+0x001E = 1`）
   - `CSM 兼容支持 (CSM Support) = 禁用`（`Setup+0x004A = 0`）
   - `ACPI 睡眠状态 (ACPI Sleep State / S3) = 禁用挂起`（`Setup+0x000A = 0`，防止 S3 唤醒丢失 MSR 状态）
   - **原版默认版（`*_DEF_*`）**：完整保留全部魔改功能，同时将四重默认存储全量恢复为原厂默认设置（默认开启 CSM、关闭 Above 4G/ReBAR 等）。
7. **Windows 11 24H2 / 25H2 微软签名级微码安全旁路 (`WIN11_MCUPDATE_TOGGLE.bat`)**：
   - 原位使用微软原生 WHQL 签名的 `mcupdate_AuthenticAMD.dll` 占位替代 `mcupdate_GenuineIntel.dll`（双备份并恢复 `TrustedInstaller` 权限），避免直接删/改名微码 DLL 导致的开机修复循环。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
HSGM-X99-PF7/
├─ PF7ZH_8M.bin                    # 8MB BIOS 区镜像（ReBarDxe 版，需配合 ReBarState.exe）
├─ PF7ZH_DEF_8M.bin                # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ PF7ZH.ROM                       # 16MB 完整镜像（ReBarDxe 版，原厂 IFD/ME + 魔改 BIOS 区）
├─ PF7ZH_DEF.ROM                   # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ PF7ZH_NATIVE_8M.bin             # 8MB BIOS 区镜像（新增：移植原生 PciBus ReBAR，绑定 Above 4G，免 ReBarState.exe）
├─ PF7ZH_NATIVE_DEF_8M.bin         # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ PF7ZH_NATIVE.ROM                # 16MB 完整镜像（新增：移植原生 PciBus ReBAR，原厂 IFD/ME + 魔改 BIOS 区）
├─ PF7ZH_NATIVE_DEF.ROM            # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_PF7_BIOS_ONLY.bat # Windows 首选：自动提权 + 备份 + 仅刷 8MB BIOS 区
├─ FLASH_WINDOWS_PF7_FULL.bat      # Windows 备用：自动提权 + 备份 + 16MB 整片刷写
├─ X_PF7.bat / X_PF7_NOBACKUP.bat  # DOS：16MB 整片刷写脚本
├─ ReBarState.exe                  # ReBAR 启用工具（仅 PF7ZH 版需要，PF7ZH_NATIVE 版免用）
├─ WIN11_MCUPDATE_TOGGLE.bat       # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                       # 本说明文档
└─ bak/
   └─ 火神革命X99_PF7_ZH_16M.rom   # 原始已汉化版 PF7 底包备份
```

| 文件 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`PF7ZH_8M.bin`** | 8,388,608 | `068bcc92e7901fb47ca22fb999a024cd` | `315d0d8c0d283f231bc1b756b0d00090455253aee3b1c9e59d3f7c0b6e57ec23` |
| **`PF7ZH_DEF_8M.bin`** | 8,388,608 | `76325a573d4b855abb62b2370507d2d9` | `3e13eef955da2b773d6b827ab4eed14545d3ef0c3db9b73aab1e50d0046dc7e2` |
| **`PF7ZH.ROM`** | 16,777,216 | `6a81c72ba92bddbb9967d9fd5128c7b2` | `7b903f92e2ad31695e5398be7330dc6b2e0e60406e159b005f4d971bf1724935` |
| **`PF7ZH_DEF.ROM`** | 16,777,216 | `e660e01fa9d79bef67f4cca64ba61491` | `dff13e2926fdc619d8c9dbbc337d22652f1ab0f7579e88b44734d61a3173a73f` |
| **`PF7ZH_NATIVE_8M.bin`** | 8,388,608 | `ca754ab34ac68a967bdd17ee238ef3a0` | `9975bf95f7e3b99304bca4601b0125a36511febb01c8b5e6f45988fa7d2c1581` |
| **`PF7ZH_NATIVE_DEF_8M.bin`** | 8,388,608 | `4972d8ef18faf5805c9f2d2fe9be0dbe` | `00d338f2ff34fc01b7a229549e9d57d864d07d06f1ccc8a67980879a2bdf51d2` |
| **`PF7ZH_NATIVE.ROM`** | 16,777,216 | `8baa90d151eed5e05dacf8b6ec19eac0` | `dfe83838cea3f8daae7959dc2fab66407a3b11d09c339c9f1d047e9ea7c39ed8` |
| **`PF7ZH_NATIVE_DEF.ROM`** | 16,777,216 | `e5805f70c08cb4f5f6e56555a8ec356f` | `c30e90360b4e986251d24dc6fbfd237b9ea4d84af71cf8dd7dff262e38807944` |
| [`bak/火神革命X99_PF7_ZH_16M.rom`](bak/火神革命X99_PF7_ZH_16M.rom) | 16,777,216 | `fbf57795d7b1e7a485ce62be4cd17007` | `632fbe04aaaee3c679e19e4b0da9de357d9815eabd9b415d9743d0c9853cf888` |

</details>
