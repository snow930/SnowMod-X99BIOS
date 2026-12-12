# 科脑 / PlexHD X99-EV3 V1.23（定制版 BIOS）

> **适用主板**：科脑 / PlexHD / Atermiter `ZX-99EV3 V1.23`（基于实机备份的华南 `X99-TF` 通刷底包，`$FID: GHX99014` / `2019-10-28` / Intel ME `9.1.37.1002`，**非科脑原厂底包**；不同于后期 `V1.51 / A9EV3403`，请勿混刷）
> **验证状态**：⚠️ 暂未实机测试（已完成完整固件结构、校验和、字库、`$SPF`/NVAR 四重默认值与指令级重定位静态校验，尚待实机上电反馈）
> **快速入口**：[📦 下载整合刷写包（Release Zip）](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.23/X99-EV3-V1.23-flash-kit.zip) · [📄 实机底包备份（X99-TF / GHX99014）](bak/ZX-99EV3_V1.23.bin)

本定制版 BIOS 基于 `ZX-99EV3 V1.23` 实机备份底包 [`bak/ZX-99EV3_V1.23.bin`](bak/ZX-99EV3_V1.23.bin) 深度定制（**经校验该实机底包实际为早期华南金牌 `HUANANZHI X99-TF` 通刷固件：`$FID: GHX99014`、编译日期 `2019-10-28`、Intel ME `9.1.37.1002`、SMBIOS Type 2 `HUANANZHI / X99-TF`，并非科脑官方原厂 `ZX-99EV3` 底包**），提供**中英对照与批注菜单、E5 v3 动态全核睿频与核/环/SA 三路独立降压（`A134C001` v5 + `PpmInitialize` 三点防覆写补丁）、移植原生 Resizable BAR 以及隐藏超频菜单全解锁**，同时完整保留底包 IFD/ME、温控与网卡/声卡驱动。

---

## ✨ 刷完能带来什么？

- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；嵌入 `SimSun 16px` 点阵字库（`901` 个字形），零缺失字形。
- **E5 v3 动态全核鸡血 + 核/环/SA 三路独立降压 + `PpmInitialize` 防覆写**：注入 `A134C001` v5 DXE 驱动并应用 `PpmInitialize` 三点防覆写补丁，自动解锁全核最高睿频并同步 IFR PL1/PL2 与 PCU CSR 功耗墙（默认 `PL1=220W / PL2=250W`），可在 BIOS 中直接设置 Core / Ring / SA 降压（`5–110 mV`）与倍频。
- **开箱支持原生 Resizable BAR（无需 `ReBarState.exe`）**：已移植实机验证的原生 ReBAR `PciBus` 驱动并重定位至 `Setup (0x72)` 结构，与 `大于 4G 地址解码`（`Setup[0x3A]`）单开关联动，甜点版默认已开启纯 UEFI 与 ReBAR。
- **隐藏超频与内存调节菜单全解锁**：解锁 `OverClocking Feature`（超频设置）、`Page Policy`（页面策略）、`Memory Training`（内存训练）与 `XE Ratio Limit`（XE 倍频限制）隐藏子菜单（原厂已在 `Memory Configuration` 内开放 `Memory Timings & Voltage Override` 时序电压菜单）。
- **精准微码清理 & 稳定性调优**：移除 `0x000306F2 rev 0x3D` 微码同时完整保留 `MPDT` 与 E5 v4 `0x000406F1 rev 0x0B00002E`，预设 C2 封装限制、禁用 C6 / PCH DMI ASPM / PCIe Root Port 1~8 L1 Substates / MemTest，兼顾鸡血降压高负载稳定性。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **核对主板型号与硬件版本**：请务必确认主板为 **科脑 / PlexHD / Atermiter `ZX-99EV3 V1.23`（16 MB SPI Flash）**。本固件采用实机通刷的 **华南 `HUANANZHI X99-TF`（`$FID: GHX99014`，`2019-10-28`，ME `9.1.37.1002`）** 16 MB 底包基座（**并非科脑自研/官方原厂底包**），与 [`Koenao-X99-EV3/`](../Koenao-X99-EV3/README.md) 的 `V1.51 (A9EV3403)` 固件基座不同，**严禁混刷**！本固件目前 **⚠️ 暂未实机测试**，刷写前务必先备份当前可点亮的完整固件，保证供电稳定、勿在高负载下操作，并建议备好编程器以防万一。
> 2. **按显卡新旧选择 `[1]` 甜点默认版或 `[2]` 原版默认版（`_DEF`）**：运行刷写脚本时需交互选择版本——**现代支持 UEFI GOP 的显卡请选 `[1]` 甜点默认版**（默认关闭 CSM、开启 Above 4G/ReBAR 与鸡血/C-State/ASPM/L1 Substates 调优）；**老显卡 / 无 GOP 亮机卡请选 `[2]` 原版默认版（`EV3V123ZH_DEF_8M.bin` / `EV3V123ZH_DEF.ROM`）**，它会恢复默认开启 CSM、关闭 Above 4G/ReBAR 等原厂默认值以防黑屏，同时完整保留中英对照与批注界面、鸡血调压、微码精简、原生 ReBAR 与菜单解锁等全部魔改功能。
> 3. **优先使用仅刷 8 MB BIOS 区脚本**：Windows 下强烈推荐优先运行 **`FLASH_WINDOWS_EV3_V123_BIOS_ONLY.bat`**，仅覆盖 8 MB BIOS 区域，完全不动主板原厂 IFD 与 Intel ME 分区，安全性最高。

---

## 🚀 三步刷写与上手

### 第一步：刷入固件
- **Windows 推荐方式（仅刷 8 MB BIOS 区）**：将整个 `Koenao-X99-EV3-V1.23` 文件夹解压到**纯英文短路径**（例如 `D:\Koenao-X99-EV3-V1.23`），右键 **`FLASH_WINDOWS_EV3_V123_BIOS_ONLY.bat`** → **以管理员身份运行**。按提示选择 `[1]` 或 `[2]` 后，脚本会自动备份当前 8 MB BIOS 区为 **`BACKUP_BIOS_PRE_EV3_V123.BIN`**，写入固件（当 FPT 询问是否继续时按 **`Y`**）。
- **其他刷写方式**：如需写入 16 MB 完整镜像，可运行 **`FLASH_WINDOWS_EV3_V123_FULL.bat`**（备份 `BACKUP_PRE_EV3_V123.BIN` 并刷入 `EV3V123ZH.ROM`）；DOS 下可将文件复制到 FAT32 DOS 启动 U 盘，引导后执行 `X_EV3_V123.bat`（或已自行备份时使用 `X_EV3_V123_NOBACKUP.bat`）。

### 第二步：清 CMOS 并按需调节降压 / 倍频
1. 刷写完成后关机断电清 CMOS（或进 BIOS 按 **`F3`** 加载优化默认值 + **`F4`** 保存退出）。
2. 此时超频总开关、原生 ReBAR（随 `大于 4G 地址解码` 开启）、纯 UEFI、C2 封装限制均已默认生效，且**默认负压为 `0 mV`** 零风险起步。
3. 如需调整降压或倍频，进入 **`Intel 平台设置 → 超频设置`** 参考下表微调：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 通俗说明 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 开启 E5 v3 动态全核鸡血与核/环调压 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | 解锁全核最高睿频；长时满载需降温可手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / `[-]` | 支持 `5–110 mV`（`5 mV` 步进），建议从 `-50 mV` 起步测试 |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下适当降 1~2 档有助于稳定 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / `[-]` | 支持 `5–110 mV`（`5 mV` 步进），避免缓存降压过深报错 |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / `[-]` | 支持 `5–110 mV`（`5 mV` 步进），运行前自动探测 `0x80000310` |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **调整电压偏移时，下方`偏移符号`必须选择 `[-]`（负压降压）！填写 `[+]` 无效。**

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第三步：开启 Windows 11 微码安全旁路
- Windows 11/10 用户如因系统自带 `mcupdate_GenuineIntel.dll` 自动加载 `306F2` 微码导致鸡血失效，请右键以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 **`Y`** 启用安全旁路（再次运行可查看状态或按 `R` 无损还原，**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**）。
- 本版采用原生 `PciBus` Resizable BAR，**无需运行 `ReBarState.exe`**，进系统用 GPU-Z 查看 `Resizable BAR` 显示 `Enabled` 即可。

---

## ❓ 常见问题与回退

- **Q：刷完开机黑屏、进不去系统或老显卡不显示怎么办？**
  - 甜点默认版默认关闭 `CSM` 并开启 `Above 4G Decoding`，部分老显卡或无 UEFI GOP 的亮机卡无法在纯 UEFI 模式下亮屏。
  - 可先清 CMOS 或借支持 UEFI 的显卡进 BIOS 开启 `CSM 兼容支持`；或者重刷时直接选择 **`[2]` 原版默认版（`EV3V123ZH_DEF_8M.bin` / `EV3V123ZH_DEF.ROM`）**。
- **Q：为什么 BIOS 里“大于 4G 地址解码”下面没有单独的 `Re-Size BAR` 选项？GPU-Z 显示 `Disabled` 怎么办？**
  - **这是正常现象，并非漏加 ReBAR**：`ZX-99EV3 V1.23` 原厂菜单与 `$SPF` 中未预留独立的 `Re-Size BAR Support` 控件，因此在 `高级 → PCI 子系统设置` 中 **`大于 4G 地址解码` 下方直接就是 `SR-IOV 支持`**。
  - 本固件已将原生 `Re-Size BAR` 直接绑定至 **`大于 4G 地址解码`（`Setup[0x3A]`）单开关联动**（无需 `ReBarState.exe`，且 `SR-IOV` 保持默认关闭）。只要确认 **`大于 4G 地址解码` = `启用`** 且 **`CSM 兼容支持` = `禁用`**，进系统用 GPU-Z 即可看到 `Resizable BAR: Enabled`；若个别老设备需要关闭 ReBAR，只需将 `大于 4G 地址解码` 改为 `禁用` 即可。
- **Q：怎么回退到刷机前或本次实机备份底包？**
  - **回退到刷机前备份**：以管理员身份在当前目录执行 `fptw64.exe -f BACKUP_BIOS_PRE_EV3_V123.BIN -bios` 即可还原 8 MB BIOS 区（若此前使用 `FULL` 脚本则备份为 `BACKUP_PRE_EV3_V123.BIN`）。
  - **回退到本次实机备份底包（`X99-TF / GHX99014`）**：将 [`bak/ZX-99EV3_V1.23.bin`](bak/ZX-99EV3_V1.23.bin) 复制到同级目录并执行 `fptw64.exe -f ZX-99EV3_V1.23.bin`（或配合 CH341A / XGecu 等编程器写入）。
  - **恢复 Windows 原版 Intel 微码**：再次以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 并按 **`R`** 即可无损还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

1. **原厂硬件基座完整保留 & 品牌印记**
   - 经静态解析确认，实机备份底包 `ZX-99EV3_V1.23.bin` 实际源自早期 **`HUANANZHI X99-TF` 通刷固件**（`$FID: GHX99014`，Build `2019-10-28`，Intel ME `9.1.37.1002`，SMBIOS `HUANANZHI / X99-TF`），并非科脑官方原厂 `ZX-99EV3` 底包。本固件完整保留底包 `0x000000..0x7FFFFF`（IFD + Intel ME）、`FV_NVRAM` 边界结构、板载 SMBIOS/DMI (`DAF4BF89 @ 0xA724B0`)、开机 Logo (`7BB28B99`) 及温控/网卡/声卡/USB/NVMe 驱动。
   - 在 `AMITSE.efi` (`B1DA0ADF`) 原位修补硬编码顶/底栏并重算 PE CheckSum（`0x00063357`），同时注入 `SnowModBrandDxe`（`5A90D301`，版本 `SnowMod-EV3-V123`）在 `ReadyToBoot` 同步 SMBIOS Type 0/1/2 Str 3/11（完整保留底包 Type 2 厂商 `HUANANZHI` 与型号 `X99-TF`）。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   - 完整汉化 `AMITSE` (`B1DA0ADF`, 135 条)、`Setup` (`899407D7`, 左栏 538 条 / 帮助 117 条) 与 `Platform` (`ABBCE13D`, 左栏 4,308 条 / 帮助 858 条)，保留 `[Original English Name]` 英文原名对照与 `[本固件]` 实效说明。
   - 在 `AMITSE` 中从零构建嵌入 **SimSun 16px 1bpp `SimpleFontPkg`**（`narrow=103`, `wide=798`，共 `901` 个字形），经独立校验覆盖全固件全部字符，**0 缺失字形**、**0 机翻黑名单词**。
3. **动态全核睿频解锁（`A134C001` v5 + `PpmInitialize` 三点防覆写补丁）**
   - 针对本板 `Platform` `IntelSetup` 变量结构（总长 **`0x17CB`** 字节，对应 `OverClocking Feature @0x161E`、`PL1/PL2 @0x13B5/0x13BC`、`Core Max OC Ratio @0x1640`、`Core Voltage Offset @0x1644`/`Prefix @0x1646`、`CLR Max OC Ratio @0x167B`、`CLR Voltage Offset @0x167F`/`Prefix @0x1681`、`SA Voltage Offset @0x1684`/`Prefix @0x1686`、`CLR Min Ratio @0x17A7`）注入精确匹配的 `A134C001-0001-4C34-9A00-000000000001` v5 DXE 驱动（`@0xB67718`）。
   - 对原厂 `PpmInitialize` (`3FFCAE95 @0x8C3C18`) 应用三点防覆写补丁（跳过 `MSR 0xCE[29]==1` 时对 `MSR 0x610` 与 PCU CSR `0x0A0040E8/EC` 的 `1.0x/1.2x` 覆写，并跳过 `ExitPmAuth` 阶段 `CAPID4[28]==0` 时对 `0x0A0040EC[31]` 的锁死），与 `A134C001` 配合解除 BIOS/PPM 侧功耗墙覆写。
4. **精准微码清理与兼容性保留**
   - 从 `FV_BB` 微码区 (`17088572 @ 0xE791F8`) 与 `FIT @ 0xD70000` 移除 Haswell-EP `0x000306F2 rev 0x3D` 微码，前移对齐剩余 4 组微码并**完整保留末尾 `MPDT` 结构** (`0xE97210`) 及 `0x000406F1 rev 0x0B00002E`（Broadwell-EP E5 v4）、`0x000406F0`、`0x000306F0`、`0x000306F1` 微码；同时确认 `FV_MAIN` 内 `17088572 @ 0xA72888` 为空占位表（仅含 `0xFF` + `MPDT`）并保持原位不动。
5. **移植原生 Resizable BAR `PciBus` 引擎（与`大于 4G 地址解码`单开关联动，免 `ReBarState.exe`）**
   - 经反汇编确认原厂 `PciBus` (`68,704 B`) 不含 PCIe ExtCap `0x15` 支持（`Setup[0x3B]` 为 `SR-IOV Support`），故从本仓库实机验证的 [`Huananzhi-X99-TF-V3.0-ReBAR-Native/`](../Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md) 移植原生 ReBAR `PciBus` (`69,440 B`, `3C1DE39F`) 并完成针对本板 `Setup (0x72)` / `IntelSetup (0x17CB)` 的全量 34 处偏移重定位（旧槽位 `0x987B68` 转为 `PAD`，新文件置于 `FV_MAIN` 尾部）；
   - 将 `Re-Size BAR Support` 直接绑定至 **`大于 4G 地址解码`（`Setup[0x3A]`）**，默认启用 `Above 4G Decoding` 并默认禁用 `CSM Support`，开机即自动激活原生 Resizable BAR。
6. **隐藏超频菜单全部解锁**
   - 解锁 `OverClocking Feature` (`0x03F0`)、`Page Policy` (`0x007D`)、`Memory Training` (`0x007E`) 与 `XE Ratio Limit` (`0x0381`) 隐藏子菜单；原厂已开放 `Memory Configuration → Memory Timings & Voltage Override` (`0x0081`)，无需插入额外 `EFI_IFR_REF` 或平移 `$SPF` 指针。
7. **四重默认存储全同步（含副 `Setup` 隔离与显式 `0x5B` 同步）**
   - 同步更新 `FV_NVRAM StdDefaults`（`FV[0]` + `FV[1]` 镜像，精确跳过 6 字节副 `Setup` 以零污染 `IntelSetup`）、`9221315B`、`FE612B72 ($SPF)` 与 `Setup`/`Platform` IFR（含 `CSM` / `Boot option filter` / `Storage` / `Video` 显式 `EFI_IFR_DEFAULT (0x5B)`）：
     - 甜点默认版：`Above 4G Decoding = Enabled`（联动开启原生 ReBAR）、`CSM Support = Disabled`、`Boot option filter = UEFI only`、`Storage / Video / Other PCI OpROM = UEFI`、`ACPI Sleep State = Suspend Disabled`、`OverClocking Feature = Enabled`、`Overclocking Lock = Disable`（反向逻辑 raw=`1`）、`CPU C State = Enable`、`Package C State limit = C2 state`、`CPU C3/C6 report = Disable`、`PCH DMI ASPM = Disabled`、`PCIe Root Port 1~8 L1 Substates = Disabled`、`MemTest = Disable`、`Command Timing = Auto`。
     - 原版默认版（`EV3V123ZH_DEF_*`）：四重默认存储全量恢复为原厂默认设置（开启 CSM、关闭 Above 4G/ReBAR 等，`FV[0..1]` 与原厂底包逐字节一致），完整保留上述全部魔改功能。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Koenao-X99-EV3-V1.23/
├─ EV3V123ZH_8M.bin                     # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ EV3V123ZH_DEF_8M.bin                 # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ EV3V123ZH.ROM                        # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ EV3V123ZH_DEF.ROM                    # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_EV3_V123_BIOS_ONLY.bat # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区
├─ FLASH_WINDOWS_EV3_V123_FULL.bat      # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_EV3_V123.bat / X_EV3_V123_NOBACKUP.bat # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat            # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # 本说明文档
└─ bak/
   └─ ZX-99EV3_V1.23.bin                # 实机备份 16MB 底包（实际为 HUANANZHI X99-TF / GHX99014，2019-10-28）
```

| 文件 | 大小 | 说明 | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- | :--- |
| [`bak/ZX-99EV3_V1.23.bin`](bak/ZX-99EV3_V1.23.bin) | `16,777,216` 字节 (`16MB`) | 实机备份 16MB 底包（实际为 `HUANANZHI X99-TF` / `$FID: GHX99014`，`2019-10-28`，非科脑原厂底包） | `b394548826538050b18e185216d9962c` | `0339f4ff092b4fb4d90615061c5cf9bd69cc2261bc7bb0a62c2f346312c46e9c` |
| `EV3V123ZH.ROM` | `16,777,216` 字节 (`16MB`) | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `8343a43bd5f50bea059a6f7457e2c125` | `b434a1177bdf891b55ea4bb2197a3a1be043a6756f4a375edf39f7845c1802e3` |
| `EV3V123ZH_DEF.ROM` | `16,777,216` 字节 (`16MB`) | 原版默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `dc77ca70aa7b3f6bb8d31e7bfc454567` | `2e7a5efbffa4e23ac005cddaaba00b1625f6739428c09f33e013e5ce045ca4bd` |
| `EV3V123ZH_8M.bin` | `8,388,608` 字节 (`8MB`) | 魔改 8MB 纯 BIOS 区（`0x800000..0xFFFFFF`，Windows 下 FPT `-bios` 推荐） | `ecd9549c5f36e5d571651f2368cf947d` | `3def62a5990f834db7fce89da0dc360bed90da1ef6af02e376c666f6aa097b7d` |
| `EV3V123ZH_DEF_8M.bin` | `8,388,608` 字节 (`8MB`) | 原版默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `0a20d4749887365c396e68022082b0da` | `414d2a8d92d55a70bd2d972c3a232df0962d25100cc78841dbf09989913906ec` |

</details>
