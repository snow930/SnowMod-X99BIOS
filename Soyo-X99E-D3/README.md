# 梅捷 SY-X99E-D3（定制版 BIOS）

> **适用主板**：梅捷 SOYO SY-X99E-D3（单路 LGA2011-3，16 MB SPI Flash，`$FID = X9P31003`）
> **验证状态**：⚠️ 暂未实机测试
> **快速入口**：[📦 下载一键刷写套件 (Soyo-X99E-D3-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Soyo-X99E-D3/Soyo-X99E-D3-flash-kit.zip)

基于梅捷 SOYO SY-X99E-D3 原厂 16 MB 固件 [`bak/x9p31003-soyo.bin`](bak/x9p31003-soyo.bin) 深度定制。**免去手动外挂 EFI 鸡血驱动**，刷完即可在全中文界面 BIOS 里直接调节核心/缓存/SA 三路负压与全核鸡血，并支持原厂原生 ReBAR 开箱生效。

## ✨ 刷完能带来什么？

- ⚡ **E5 v3 全核鸡血 + 三路独立降压（v5）**：内置 `A134C001` v5 鸡血引擎，支持 **核心（IA）/ 缓存（CLR）/ 系统代理（SA）** 三路独立负压（`5–110 mV`）与功耗墙放宽；完整保留 E5 v4 微码，插 v4 CPU 也能直接点亮。
- 🌐 **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置 907 字形 `SimSun 16px` 点阵字库，全部字符 0 缺字、0 术语黑名单命中，保留原厂 `SOYO / X99E-D3` 型号标识与 SnowMod 品牌印记。
- 🚀 **原厂原生 ReBAR 开箱即用**：保留原厂原生 `PciBus` ReBAR 引擎并默认开启，清 CMOS 后自动生效，**无需运行 `ReBarState.exe`**。
- 🔓 **解锁隐藏超频菜单**：开放 `超频设置`、`页面策略`、`内存训练`、`XE 倍频限制`、`SOCKET RAPL Config` 与 `CPU C State` 隐藏限制（原厂已开放内存时序与电压调节）。
- 🛡️ **开箱甜点调优 + Win11 微码安全旁路**：默认关闭 CSM、优化 C2 状态与 PCIe L1/ASPM 稳定性，关掉 S3 睡眠防止唤醒丢设置；配套 `WIN11_MCUPDATE_TOGGLE.bat` 一键安全旁路 Win11 24H2/25H2 系统微码。

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **未实机测试提醒 & 核对型号**：本固件 **⚠️ 暂未实机测试**（已完成全部 FV/FFS 校验和、224 路 LZMA 流、点阵字库、原厂 IFD/ME 逐字节一致校验、`audit-ffs` 与 `capstone` 反汇编审计，尚待实机反馈）。刷写有风险，请确认主板为 **梅捷 SOYO SY-X99E-D3（单路 LGA2011-3，16 MB SPI Flash）**，刷前保证供电稳定。
> 2. **刷写时选 `[1]` 还是 `[2]`？**：运行脚本时会提示选择版本：
>    - **`[1]` 甜点默认版（`X99ED3ZH_8M.bin` / `X99ED3ZH.ROM`，现代显卡推荐）**：默认关闭 CSM、开启 Above 4G 与原生 ReBAR，并启用鸡血/C-State/ASPM 调优。
>    - **`[2]` 原版默认版（`X99ED3ZH_DEF_8M.bin` / `X99ED3ZH_DEF.ROM`，老显卡兼容）**：保留全部魔改功能及中英对照与批注菜单，同时把默认设置恢复为原厂默认（默认开启 CSM、关闭 Above 4G/ReBAR），**专为关闭 CSM 后黑屏的老显卡 / 无 GOP 显卡准备**。
> 3. **优先只刷 8 MB BIOS 区**：解压后请把目录放到**纯英文短路径**（例如 `C:\X99ED3\`），优先右键以管理员身份运行 **`FLASH_WINDOWS_X99ED3_BIOS_ONLY.bat`** 仅刷写 8 MB BIOS 区——不动原厂 IFD 与 ME，风险最低且自带字节校验与回读核对。

## 🚀 三步刷写与上手

### 第一步：一键刷入 BIOS

1. 将套件解压到**纯英文短路径**（例如 `C:\X99ED3\`，避免中文路径导致 FPT 报错）。
2. 右键 **`FLASH_WINDOWS_X99ED3_BIOS_ONLY.bat`** → 选择 **以管理员身份运行**。
3. 根据你的显卡选择 **`1`**（甜点默认版，现代显卡推荐）或 **`2`**（原版默认版，老显卡防黑屏），确认主板型号后输入 **`Y`**；脚本会先备份当前 8 MB BIOS 区到 `BACKUP_BIOS_PRE_X99ED3.BIN`，随后写入固件（FPT 询问是否继续时按 **`Y`**）并自动回读校验。（如需 16 MB 整片刷写可用 `FLASH_WINDOWS_X99ED3_FULL.bat`，DOS 启动盘环境可用 `X_X99ED3.bat`。）
4. 校验通过后按提示重启电脑。

### 第二步：清 CMOS 与新手调压推荐

1. 重启后请**清一次 CMOS**（或进 BIOS 按 **`F3`** 加载优化默认值，再按 **`F4`** 保存并重启），让全部默认调优参数彻底生效。
2. 默认状态下负压为 `0 mV` 零风险，鸡血总开关、C2 防掉压与原生 ReBAR（甜点版）均已默认启用。
3. 如需给 CPU 降压降温或自定义倍频，进入 BIOS：**`Intel 平台设置 → 超频设置`**：

| 设置项（`Intel 平台设置 → 超频设置`） | 怎么填（新手推荐） | 大白话说明 |
|---|---|---|
| `超频功能总开关` | `启用`（已默认开启） | 鸡血与调压总开关，想暂时关闭调压和鸡血时禁用即可 |
| `核心最大超频倍频` | `0`（自动满血）或按需填倍频 | `0` 自动解锁全核最高睿频；想控温降噪可手动限频 |
| `核心电压偏移` / `偏移符号` | `40` ~ `50` / **`[-]`** | 建议 Core 从 `-40 ~ -50 mV` 起步烤机，逐级微调（`5..110 mV`） |
| `环形总线电压偏移` / `偏移符号` | `35` / **`[-]`** | 建议 CLR 从 `-35 mV` 起步测试，避免缓存降压过低报 WHEA |
| `Uncore (SA) 电压偏移` / `偏移符号` | `0` 或 `20` ~ `30` / **`[-]`** | SA（非核心/系统代理）单独降压，大内存/四通道建议保守或留 `0` |
| `封装 C 状态限制` / `C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（已默认） | 防止大幅降压下轻重负载切换瞬间冻屏重启 |

> [!WARNING]
> **调压时 `偏移符号` 必须选 `[-]`（负号）！** 本固件已将三路默认符号预设为 `[-]`，请勿改为 `[+]`，调低电压后务必烤机测试稳定性。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第三步：开启 Win11 微码安全旁路

1. 进入 Windows 后，右键以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`**，按 **`Y`** 启用微软签名微码旁路（避免 Win11 24H2/25H2 自动加载微码导致鸡血失效；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**）。
2. 本版使用原厂原生 `PciBus` ReBAR 引擎，**无需运行 `ReBarState.exe`**。
3. **重启电脑**，打开 HWiNFO / CPU-Z / GPU-Z 即可确认全核睿频、三路负压与 ReBAR 全部生效。

## ❓ 常见问题与回退

**Q：刷完开机黑屏、卡自检或显示器无信号怎么办？**
- 常见于不支持纯 UEFI 的老显卡或无 GOP 显卡在关闭 CSM 后无画面输出。请先尝试断电扣电池清 CMOS；若仍黑屏，可临时更换带 GOP 的显卡或使用编程器刷入 **`[2]` 原版默认版（`X99ED3ZH_DEF_8M.bin` / `X99ED3ZH_DEF.ROM`）**，它会默认开启 CSM。

**Q：进系统后 GPU-Z 显示 ReBAR 是 Disabled 怎么办？**
- 本版为原生 ReBAR，无需 `ReBarState.exe`。如果你刷的是 `[2]` 原版默认版（`_DEF`），进 BIOS 开启 `Above 4G Decoding` 和 `Re-Size BAR Support` 并关闭 `CSM` 即可；如果刷的是 `[1]` 甜点版仍显示禁用，请清一次 CMOS 或进 BIOS 按 `F3` 载入优化默认再按 `F4` 保存。

**Q：怎么回退到刷机前或官方原厂底包？**
1. **方式一（最推荐，还原刷机前备份）**：在纯英文目录中用管理员终端执行（还原刷写脚本自动生成的 8 MB 备份）：
   `fptw64.exe -f BACKUP_BIOS_PRE_X99ED3.BIN -bios`
2. **方式二（刷回原厂 16 MB 底包）**：将 [`bak/x9p31003-soyo.bin`](bak/x9p31003-soyo.bin) 复制到当前纯英文目录，用管理员终端执行：
   `fptw64.exe -f x9p31003-soyo.bin`
3. **还原 Win11 原版微码**：运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 **`R`** 即可一键无损恢复。

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于梅捷 **SOYO SY-X99E-D3** 原厂 16 MB 固件 [`bak/x9p31003-soyo.bin`](bak/x9p31003-soyo.bin)（`$FID = X9P31003`，2025-03-26，SMBIOS Type 2 保留原厂 `SOYO / X99E-D3`）深度定制。已完成全部 FV/FFS 校验和、224 路 LZMA 流、SimSun 16px 零缺字点阵、四重默认存储同步、原厂 IFD/ME 逐字节一致性校验、`audit-ffs` 与 `capstone` 反汇编审计。

1. **原厂基底与品牌印记（IFD / ME / SMBIOS / Logo）**
   - `X99ED3ZH.ROM` 与 `X99ED3ZH_DEF.ROM` 的前 8 MB（`0x00000000–0x007FFFFF`，IFD + Intel ME）与 [`bak/x9p31003-soyo.bin`](bak/x9p31003-soyo.bin) 逐字节一致（`[:0x800000]` SHA-256 = `ed834428b83787ed16ba1f7fb4e36246fa6ba873e77d94969a9482b6954ed533`）；
   - `AMITSE.efi` 顶底栏更新为 `SnowMod-X99BIOS`（重算 PE CheckSum 并保留 `%04x` / `%x.%02x.%04x`）；开机 Logo (`7BB28B99`) 替换为 `1920×1080 8bpp` 线性灰度 SnowMod Logo；
   - `SnowModBrandDxe` (`5A90D301`, `4,184 B`) 在 `ReadyToBoot` 更新 Type 0（`SnowMod-X99BIOS (AMI)` / `SnowMod-X99ED3-V10` / `12/07/2026`）、Type 1（`SY-X99E-D3 (SnowMod-X99BIOS)`）、Type 2 Version（`V1.0 / SnowMod-X99ED3-V10`）与首条 Type 11 OEM 串，**完整保留 Type 2 原厂厂商与型号（`SOYO / X99E-D3`）**。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   - 左栏精简中文，右栏帮助首行保留 `[Original English]`；`Setup` 左栏 `674` / 帮助 `150`、`Platform` 左栏 `4043` / 帮助 `833`、`AMITSE` `161` 条全部汉化；
   - 从零构建 **907 字形**（103 半角 + 804 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中、格式符 100% 一致**。
3. **`A134C001` v5 全动态鸡血 + 三路负压 + PCU CSR RAPL 同步 + `PpmInitialize` 解耦**
   - 针对本板 `IntelSetup`（总长 **`0x17CB`**，`OverClocking Feature = 0x161E`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset/Prefix = 0x1644/0x1646`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset/Prefix = 0x167F/0x1681`、`CLR Min Ratio = 0x17A7`、`Uncore(SA) Voltage Offset/Prefix = 0x1684/0x1686`、`PL1 = 0x13B5`、`PL2 = 0x13BC`）注入单路 `A134C001` v5 驱动（`11,264 B` PE，诊断变量 `SoyoA134Dig`，`DEPEX = 665E3FF6... AND 0067835F...`）；
   - 支持 IA（`0x80000011`）、CLR（`0x80000211`）、SA（`0x80000310` 探测后写 `0x80000311`）三路独立 `[-]` 负压（`5–110 mV`，`5 mV` 步进，禁 `+` 正压），写前后轮询 `MSR 0x150[63] RUN_BUSY`；
   - `MSR 0x610` 采用 `IFR 用户优先 + 205W/230W 兜底 + 300W/350W 钳位`（动态 `0x606[3:0]` 换算 + RMW 保留 `Tau/Clamp`，禁设 `bit 63` Lock，保证 `PL2 >= PL1`），同步 RMW 写入 PCU CSR **`0x0A0040E8 / 0x0A0040EC`**（禁设 `bit 31` Lock）；
   - `PpmInitialize (3FFCAE95)` 完成三点补丁（`0x1F93`/`0x2FF7`/`0x32BE`），解除 `MSR 0xCE[29]` 覆写与 `ExitPmAuth` 锁死（零售 Xeon E5 v3 等 `MSR 0xCE[29]==0` 芯片仍受 `pcode` 硅片熔丝约束，`[待实机验证]`）。
4. **隐藏超频菜单解锁（原厂已开放内存时序）**
   - 解锁 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)`、`XE Ratio Limit (0x0381)`、`SOCKET RAPL Config (0x03C0)` 与 `CPU C State` 隐藏限制；
   - 原厂 `Memory Timings & Voltage Override (0x0081)` 已开放，未插入 15 字节 `EFI_IFR_REF`。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4，保留 `MPDT`）**
   - 移除 `0x000306F2 rev 0x3D`，保留 `0x0306F1 (0x80000013)`、`0x0406F0 (0x00000014)` 与 **E5 v4 `0x0406F1 rev 0x0B000038`**，`MPDT` 完整保留并同步维护 `FIT`（保持 `C_V=0`）。
6. **原厂原生 `PciBus` Resizable BAR 开箱启用（路径 A）**
   - 原厂 `PciBus (3C1DE39F)` 已原生支持 PCIe ExtCap `0x15`，分别读取 `Setup[0x47]`（`Above 4G Decoding`）与 `Setup[0x48]`（`Re-Size BAR Support`）；默认已双双开启并关闭 `CSM`，清 CMOS 后无需 `ReBarState.exe`。
7. **四重默认存储全同步**
   - `FV[0] StdDefaults` + `9221315B` + `$SPF (FE612B72，含 ndef>0 尾部 DefaultId=0/1)` + `Setup/Platform IFR`（含 `CSM/Storage/Video` 显式 `EFI_IFR_DEFAULT 0x5B`）同步甜点配置：`Above 4G = Enabled`、`Re-Size BAR = Enabled`、`CSM = Disabled`、`Storage/Video/Other PCI OpROM = UEFI`、`ACPI Sleep State = Suspend Disabled`、`OverClocking Feature = Enabled`、`Overclocking Lock = Disabled`（反向 `raw=1`）、`Package C State limit = C2`、`CPU C3/C6 = Disabled`、`PCH DMI ASPM = Disabled`、`PCIe L1 Substates (RP1..8) = Disabled`、`MemTest = Disabled`、`Command Timing = Auto`、`Bi-directional PROCHOT# = Enabled`、`IA/CLR/SA Offset Prefix = [-]`；
   - **原版默认版（`X99ED3ZH_DEF_8M.bin` / `X99ED3ZH_DEF.ROM`）**：完整保留全部魔改功能，同时将四重默认存储全量恢复为原厂默认设置（默认开启 CSM、关闭 Above 4G/ReBAR 等）。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Soyo-X99E-D3/
├─ X99ED3ZH_8M.bin                       # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ X99ED3ZH_DEF_8M.bin                   # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ X99ED3ZH.ROM                          # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ X99ED3ZH_DEF.ROM                      # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_X99ED3_BIOS_ONLY.bat    # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_X99ED3_FULL.bat         # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_X99ED3.bat / X_X99ED3_NOBACKUP.bat  # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat             # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                             # 本说明文档
└─ bak/
   └─ x9p31003-soyo.bin                  # 原厂 16MB 底包（$FID = X9P31003）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`X99ED3ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `ba75809c7a77a5cc703f8aef743fb58b` | `b35c7d43f0d3116584ad1ebf886236f461758ec98a00c3e33f861162e5ad1ebf` |
| **`X99ED3ZH_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `d0ab908f0ff10245ca0deffbe314c3ef` | `6e9f3311380e9d9192a093eb328ef2a64762c0fd01e1cc11d073146be1152d56` |
| **`X99ED3ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `a2c695e3b0d64629507564d1f201d48a` | `4714dfda07b84ba3f8322135babdd6ee910e53c70f0b8d812f4e9e5f51916d19` |
| **`X99ED3ZH_DEF.ROM`** | `16,777,216` | 原版默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `9a2ccdad9385150b5f75821f36160ee5` | `33120cd07ad8f1ddb4efab904ef990851b28d700602531206702ae0be55c5912` |
| [`bak/x9p31003-soyo.bin`](bak/x9p31003-soyo.bin) | `16,777,216` | 原厂 16MB 底包（`X9P31003`） | `4a66901b28c128bcf01f101aa4f6b512` | `0c761eecdaf4fa87e0d4ab1466806aed67810b07bc911cc0f922e2d8804a8aac` |

</details>
