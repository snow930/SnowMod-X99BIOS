# 华南金牌 X99-F8D V2.0 双路（定制版 BIOS）

> **适用主板**：华南金牌 HUANANZHI X99-F8D V2.0 双路（16 MB SPI Flash） ｜ **验证状态**：⚠️ 暂未实机测试
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Huananzhi-X99-F8D-V2.0/Huananzhi-X99-F8D-V2.0-flash-kit.zip)

基于华南官方 **X99-F8D V2.0** 原厂底包 [`bak/F8DV27.bin`](bak/F8DV27.bin)（`$FID = X9F8D006`，`2023-03-22`）深度定制，完整保留原厂 IFD/ME、SMBIOS/DMI 硬件标识、Super I/O (`GenericSio` / `SioDxeInit`) 与板载双千兆网卡 DSDT/UNDI 支持；提供中英对照与批注界面、双路全动态鸡血、三路负压、功耗墙解耦与单开关原生 Resizable BAR（移植自同厂 `F8DV311` 原生 `PciBus`）。

---

## ✨ 刷完能带来什么？

- **专为玩家重构的中英对照与批注菜单**：基于原厂英文 `AMITSE`、`Setup` 与 `Platform` 汉化，右栏帮助置顶 `[Original English Name]` 英文原名对照与 **`[本固件]`** 实效批注；嵌入同源 `SimSun 16px` 点阵字库（`103` 窄 + `813` 宽，共 `916` 字形），**0 缺字**、无空白点阵。
- **双路全动态 E5 v3 鸡血 + IA/CLR/SA 三路负压 & 功耗墙解耦**：内置 `A134C001` v5 主引擎与 `F8dv2MpAll` 双路同步驱动，支持核心（IA）、环形总线（CLR）与系统代理（SA）三路 `5–110 mV` 独立负压，并解耦 `PpmInitialize` 覆写使 PL1/PL2（默认兜底 `205W/230W`，上限 `300W/350W`）可按菜单生效；插 E5 v4 自动跳过倍频解锁并保留调压。
- **同系 `F8DV311` 原生 Resizable BAR**：从华南同系列新版 `F8DV311`（`$FID = X9F8D012`）移植原生 ReBAR `PciBus`（含 PCIe ExtCap `0x15` 枚举）并按 `F8DV27` 真实 `Setup`（`0x7D` 字节）指令级重定位 `GetPolicy`，绑定至 **`大于 4G 地址解码`（`Above 4G Decoding`）**，开箱默认开启并关闭 `CSM`，无需运行 `ReBarState.exe`。
- **完整保留 Super I/O / WOL / ACPI 原厂底座并解锁隐藏菜单**：保留 `F8DV27` 原厂 `GenericSio`、`SioDxeInit` 与板载 Realtek 双网口 (`RTLG`/`RTLA`) `_PRW` 及 **`Lan Wake up Control = Enabled`** 默认值；默认开启超频、封装 `C2`、禁用 `C3`/`C6`/`DMI ASPM`/`PCIe RP L1 Substates`/`MemTest`，并解锁 `OverClocking Feature`、`Page Policy`、`Memory Training`、`XE Ratio Limit` 与原厂遗漏入口的 `Memory Timings & Voltage Override` (`Form 0x81`)。
- **Win11 24H2/25H2 微码安全旁路**：配套 `WIN11_MCUPDATE_TOGGLE.bat`，采用微软原厂 WHQL 签名文件占位替代，避免直接删文件引发的开机修复循环。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **核对主板型号与测试状态**：请确认主板为 **华南金牌 X99-F8D V2.0 双路（16 MB SPI Flash）** 后再刷写。本版本全部容器、PE 校验和、重定位、IFR 表单与字库覆盖检查均已通过，但**暂未在真实 X99-F8D V2.0 主板上实机测试**，请务必先做好备份。
> 2. **按显卡选择 `[1]` 或 `[2]`**：
>    - 现代支持 UEFI GOP 的显卡 + GPT 系统盘（含虚拟化 ESXi/PVE UEFI 引导）请选 **`[1]` 甜点默认版**（`F8DV2ZH_8M.bin`，默认关 CSM、开 Above 4G/原生 ReBAR）；
>    - 老显卡、无 GOP 亮机卡、传统 MBR 引导或不确定兼容性，请选 **`[2]` 原版默认版**（`F8DV2ZH_DEF_8M.bin`，保留全部魔改功能与菜单解锁但默认开启 CSM）。
> 3. **强烈推荐仅刷 8 MB BIOS 区**：优先运行 **`FLASH_WINDOWS_F8DV2_BIOS_ONLY.bat`**（自动备份原片至 `BACKUP_BIOS_PRE_F8DV2.BIN`、8MB 硬拦截与 `SHA256` 回读校验），不触碰原厂 IFD 与 ME。

---

## 🚀 三步刷写与上手

### 第 1 步：一键刷入（Windows）

1. 将解压后的 `Huananzhi-X99-F8D-V2.0` 文件夹放到**纯英文短路径**下（例如 `D:\F8DV2\`）。
2. 右键 **`FLASH_WINDOWS_F8DV2_BIOS_ONLY.bat`** → **以管理员身份运行**（自动备份 `BACKUP_BIOS_PRE_F8DV2.BIN` 并校验 `8,388,608` 字节）。
3. 输入 **`1`**（甜点版 `F8DV2ZH_8M.bin`）或 **`2`**（原版默认版 `F8DV2ZH_DEF_8M.bin`），FPT 提示确认时按 **`Y`**。

> **备用方式**：完整 16 MB 刷写可运行 **`FLASH_WINDOWS_F8DV2_FULL.bat`**；DOS/FreeDOS 下运行 **`X_F8DV2.bat`**。

### 第 2 步：清 CMOS & 按需调降压

1. 刷写完成后关机断电清一次 CMOS，或进 BIOS 按 `F3` 加载优化默认值再按 `F4` 保存重启。
2. 若用于 **ESXi / Proxmox VE 虚拟化或需要网络唤醒 (WOL)**，请注意检查本节与下方 FAQ 中针对 `WOL` 与高延迟问题的关键选项说明。
3. 进入 **`Intel 平台设置 → 超频设置`** 按需微调（双路平台只需设定一次，[`F8dv2MpAll`](src/README.md) 会自动同步至双路两颗处理器）：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 说明 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（甜点版已默认） | 动态鸡血与调压总开关；禁用后驱动不改任何 MSR |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或 `36` | `0` 自动解锁全核最高睿频；长时高载可手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / **`[-]`** | 建议从 `-50 mV` 起步做稳定性测试（有效 `5–110 mV`） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` 或 `29`（默认 `0` = 自动） | 降 1~2 档可改善大内存多通道满载稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / **`[-]`** | 有效 `5–110 mV`；须选 **`[-]`** |
| `非核心 (Uncore) → 非核心电压偏移 / 偏移符号` | `0` ~ `30` / **`[-]`** | 零售版 Xeon 若不支持 Domain 3 会自动安全跳过 |
| `CPU C 状态控制 → 封装 C 状态 / C3 / C6` | `C2 状态` / `禁用` / `禁用` | 降低负压轻重负载切换掉压风险与核间唤醒延迟 |
| `功耗限制 → 长时/短时功耗限制` | `220` / `250`（上限 `300` / `350`） | 填 `0` 回退 `205W/230W`，保证 `PL2 ≥ PL1` |

> [!WARNING]
> 三路电压偏移的 **`偏移符号` 必须选 `[-]`**！驱动只处理负压，`[+]` 正压会被忽略。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第 3 步：Win11 微码开关（仅 E5 v3 鸡血需要）

- 若使用 **E5 v4** 或 **ESXi / Linux 宿主机**，可跳过本步；Windows 11（含 24H2/25H2）用户请以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 **`Y`** 启用微软签名旁路。

---

## ❓ 常见问题、ESXi WOL 与网卡高延迟排查

- **Q：ESXi / Linux 下关机后无法网络唤醒 (WOL) 怎么排查？**
  1. **BIOS 侧确认**：进入 `Boot / 启动 → 板载网卡网络唤醒 (WOL)`（`Lan Wake up Control`，`Setup[0x73]`）确认为 `Enabled`（本版甜点与默认版均**默认启用**）；`Chipset / PCH → 断电恢复状态 (AC Power Loss)` 建议设为 `Power Off` 或 `Last State`，部分版本设为 `Power On` 会影响 S5 待机供电切换；可在 `Advanced → USB Configuration` 适当测试 `ErP / Deep Sx`（本底包已留默认非深睡眠）。
  2. **OS/驱动侧确认（关键）**：ESXi 常见 **r8168 / Realtek 驱动在系统正常关机时不会配置 PHY 进入 Magic Packet 监听模式**（或清空 PME Enable），而在带内（Windows `关机唤醒=启用` / Linux `ethtool -s eth0 wol g`）关机则生效：
     - 若需 ESXi S5 WOL，建议使用支持 `WakeOnMagicPacket` 的版本驱动（`esxcli system module parameters set -m r8168 -p ...` 或社区 `r8111`/`r8168` 参数），并在 `esxcli network nic set` / 电源断电前验证网口黄/绿灯在 S5 关机后**仍然常亮/闪烁**；若关机后网口灯彻底熄灭，说明系统关机流程关闭了板载网卡 PHY 供电（非主板 `_PRW` 缺失所致——本板 `DSDT` 已完整定义 `RTLG` (`RP05`) 与 `RTLA` (`RP07`) `_PRW (0x0D, 0x04)` 及 `Lan Wake up Control`）。
- **Q：ESXi / 软路由出现「网卡周期性 ~990ms 极高延迟 / 抖动」如何排查？**
  1. **PCIe ASPM / L1 Substates（本版甜点默认已全关）**：Realtek 8111/8168 系列在开启 `PCH DMI ASPM` / `PCIe L1 Substates` 时在虚拟化环境下极易触发接近 `1s`（~990ms）的链路 L1/CLKREQ 恢复卡顿；本版甜点已默认关闭 `DMI ASPM` 及全部 8 组 `RP L1 Substates`。
  2. **CPU 深度 C-State & C2/C6（本版甜点默认已限制在 `C2` 并关 `C3/C6`）**：ESXi 下可同时在宿主机检查 `Power.CpuPolicy`（设为 `High Performance`）并禁用 `USB/板载串口空闲节能`，避免中断合并/DMA 重唤醒超时。
  3. **网卡 EEE（节能以太网）与 ESXi 驱动兼容性**：使用 `ethtool --show-eee`（Linux）或检查交换机侧端口是否与板载 `RTL8111H` 协商了 `EEE / Green Ethernet`，以及确认未使用有 known stall 的 `vmklinux` 旧版 `r8168`（可尝试禁用 `tso`/`lro`、`InterruptThrottleRate` 或对比直通独立 Intel 网卡排查）。
- **Q：为什么不直接用 `F8DV311` 作为基础底包？**
  - 经逐模块反汇编对比，`F8DV311`（`2024-11-08`）除加入 4 个 Intel `SpsPei/SpsSmm/SpsDxe` 模块外，其 `GenericSio`（`27,872 → 28,064` B）、`SioDxeInit`（`9,888 → 10,112` B）及 IFD `0x0` 页均与 `F8DV27` 存在差异，对应主板硬件/SIO 版本可能不同。因此保留经过实机普及的 **`F8DV27`** 作为底座，仅安全移植 `F8DV311` 的原生 ReBAR `PciBus`（同厂同系、PE 层无 SIO 耦合），兼顾稳定性与原生 ReBAR。
- **Q：怎么回退原厂 BIOS？**
  - 回退刷前备份：`fptw64.exe -f BACKUP_BIOS_PRE_F8DV2.BIN -bios`；回退原厂底包：`fptw64.exe -f bak\F8DV27.bin`。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与校验值</summary>

1. **双路驱动架构（`A134C001` v5 + `F8dv2MpAll`）**：
   - `F8DV27` 内置 AMI 变体 `EFI_MP_SERVICES_PROTOCOL`（`{3FDDA605-A76E-4F46-AD29-12F4531B3D08}`）；`F8dv2MpAll`（GUID `425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E`）同时支持 `…3D08` 与 `…3C08` 探测与 `RegisterProtocolNotify`，在 `ExitPmAuth` 锁死前将 Socket 0 `MSR 0x150`（IA/CLR/SA 负压）、`0x1AD..0x1AF`、`0x620`、`0x610`、Socket 1 PCU CSR `0x0A0040E8/EC` 及 `0x194[20]` 完整同步至 Socket 1；详情见 [`src/README.md`](src/README.md)。
2. **`PpmInitialize` (`3FFCAE95`) 3 处补丁**：
   - `+0x1F98` (`72 08 → EB 08`)：永不置位 `0x0A0040EC[31]` 锁位；
   - `+0x2FFB` (`0F 83 → 90 E9`)：跳过 `MSR 0x610` 功耗墙覆写；
   - `+0x32CA` (`0F 83 → 90 E9`)：跳过 PCU CSR `0x0A0040E8/EC` 功耗墙覆写。
3. **同源移植 `F8DV311` 原生 `PciBus` (`3C1DE39F`)**：
   - `0xE5A4` 读取大小 `0x7E → 0x7D`；`0xE6DC` `Re-Size BAR Support` 偏移 `0x49 → 0x48`（绑定至 `Above 4G Decoding`）；其余 32 处 `[rsi+0x4A..0x6B]` 字段读取全部 `-1` 对齐回 `F8DV27` `Setup` 结构；保留 `Setup[0x73] Lan Wake up Control` 不受错位影响。
4. **`FV_BB` 精确微码移除**：
   - 移除 `17088572` (`0xE91118`) 内 `0x306F2` rev `0x3D`（`0x8400` B），紧凑前移 `0x406F0` / `0x406F1`，完整保留 `0x306F1`、`0x406F0`、`0x406F1` (E5 v4) 与 `MPDT`，并同步更新 `FIT` (`0xD90000`) 指针。
5. **隐藏菜单解锁与 `$SPF` 同步**：
   - 解锁 `0x03F0 OverClocking Feature`（`12 06 DA 13 FF 00`）、`0x007D Page Policy`、`0x007E Memory Training` 与 `0x0381 XE Ratio Limit`；并在 `Form 0x4`（`0x38A4C`）补回原厂遗漏的 `Form 0x81 内存时序与电压手动调节` 入口，`FE612B72 ($SPF)` 内 `2,114` 条 IFR 偏移自动 `+15` 平移。
   - **`SnowMod-F8D-V2.1` 修复记录**：恢复 `$SPF` (`FE612B72`) 内部缺失的 `0x18` Freeform Subtype GUID 节头与 `0x15` UI 节封装并写入精确 LZMA 解压长度，同步修正 `A134C001` 小端序 `DEPEX`。

| 文件 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`F8DV2ZH_8M.bin`** | 8,388,608 | `542ebe163b0ca6ee8dc36c788890faba` | `2b68a8ce3018141add6d916f5d401a5d090f0d0ead482d9fdf6d491f5ff37d32` |
| **`F8DV2ZH_DEF_8M.bin`** | 8,388,608 | `cf16b525e1563ae36f69d20996d0bf3d` | `0141fb6585e09d09ca903686c337dc9d1d935da3329290fdfd36827c83a33e8a` |
| **`F8DV2ZH.ROM`** | 16,777,216 | `a23119a9d47f6b153174df252423b55f` | `5ab7a91811acb1461d4020719bf29f7a2432bfd73033a86836907e2b4f95534a` |
| **`F8DV2ZH_DEF.ROM`** | 16,777,216 | `5be3cb083de3d231e77740dd2adea736` | `caef5a65325f94b1865501af8cbc960db7efef229804db915ba093b04fc6dfd5` |
| [`bak/F8DV27.bin`](bak/F8DV27.bin) | 16,777,216 | `ff1890bd5dd163b29a25ff2a17cff29b` | `b83be0b49c0bfc036a9fa4d5c4491375f190edb485be444ddc1f61bcd4395e30` |
| `src/A134C001.efi` | 11,776 | `632e0f33c10ff98f946116b00eeac7a9` | `6889c1d8af8a48c5dadd2e6c309e962935993607ac7564f35812c509bb1a67e9` |
| `src/F8dv2MpAll.efi` | 8,192 | `301af8a2e63945848b550edb09bde1fe` | `54811833e0f2e428451e35da2b03f3d81f96ad2606be50e86c850fa78682dfe1` |
| `src/SnowModBrandDxe.efi` | 4,096 | `dedb7162be0511c9bd2e3de6af54f584` | `df0b3232b25490ff7fc395da3d8b2b0a51917ce5b847ee5390ade8444550b4de` |
| `fparts.txt` | 9,857 | `98e6115a9af61d0e3ccbd4d92bad7177` | `85692f7cfe2488c15329660461bc79991288ca917df36703d08e972ac11cf9f` |
| `fpt.exe` | 688,816 | `ba1f937958ddf06165b5323332b86414` | `96f4785b1488b9b2dbe7a33aa32fcadceb79ef7f28d0296bb183355fc002598b` |
| `fptw64.exe` | 1,325,016 | `7ca20261da7995b382c11a15b2171553` | `b7e942e903f5f6bba84c3e9294edc8cc097c1173ca249a41a4cca1ab9e15a697` |
| `idrvdll32e.DLL` | 61,952 | `daf7e1330087bf1093bd307a4bffd36f` | `65a34921ede066338d9717ddfa134b54294bb81509d40061d2f4bc441fc392c5` |
| `pmxdll32e.DLL` | 114,176 | `1891b27af49e866e290a0441c7dc00e9` | `1882c65036142fee6b89042e2b7bf383aaa8e151b65942f5b74c03ab5cc4e5f9` |

</details>
