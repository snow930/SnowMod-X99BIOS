# 昂迅 X99-DD41 V1.0 双路（定制版 BIOS）

> **适用主板**：昂迅 X99-DD41 V1.0 双路（16 MB SPI Flash） ｜ **验证状态**：⚠️ 暂未实机测试
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD41-V1.0/X99-DD41-flash-kit.zip)

基于昂迅官网 **X99-DD41 V1.0** 原厂套件 [`bak/X9D41005.bin`](bak/X9D41005.bin)（`2024-06-02`）深度定制，完整保留原厂 IFD/ME、SMBIOS/DMI 硬件标识、TPM 1.2/2.0 协议栈与内存/PCIe 原厂调校参数，提供中英对照与批注界面、双路全动态鸡血、三路负压、功耗墙解耦与单开关原生 ReBAR。

---

## ✨ 刷完能带来什么？

- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；嵌入同源 `SimSun 16px` 点阵字库（`917` 字形），全固件 0 缺字、无空白点阵。
- **双路全动态 E5 v3 鸡血 + IA/CLR/SA 三路负压 & 功耗墙解耦**：内置 `A134C001` v5 主引擎与 `Dd41MpAll` 双路同步驱动，支持核心（IA）、环形总线（CLR）与系统代理（SA）三路 `5–110 mV` 独立负压，并解耦 `PpmInitialize` 覆写使 PL1/PL2（默认兜底 `205W/230W`，上限 `300W/350W`）可按菜单生效；插 E5 v4 自动跳过倍频解锁并保留调压。
- **单开关原生 Resizable BAR**：移植同源 `X99-DD31` 原生 `PciBus` ReBAR 引擎并绑定至 `Above 4G Decoding`（菜单内无单独 ReBAR 项属正常设计），开箱默认开启并关闭 `CSM`，无需运行 `ReBarState.exe`。
- **开箱即用稳定性调优**：默认开启超频总开关、默认负压 `0 mV` 零风险起步，封装 C 状态默认设为 `C2` 并关闭 `C3/C6`、关闭 ASPM/L1/MemTest 并解锁隐藏超频与内存菜单；另附原版默认版镜像兼容无 GOP 老显卡。
- **Win11 24H2/25H2 微码安全旁路**：配套 `WIN11_MCUPDATE_TOGGLE.bat`，采用微软原厂 WHQL 签名文件占位替代，避免直接删文件引发的开机修复循环。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **核对主板型号与测试状态**：请务必确认主板为 **昂迅 X99-DD41 V1.0（16 MB SPI Flash）** 后再刷写。本版本由 SnowMod v5 体系按实测结构完整重建，容器/PE/IFR/字库校验均已通过，但**暂未在真实 X99-DD41 V1.0 主板上实机测试**，请务必先做好备份再动手。
> 2. **刷机时按显卡选择 `[1]` 或 `[2]`**：运行刷写脚本时会提示二选一——主流支持 UEFI GOP 的显卡 + GPT 系统盘请选 **`[1]` 甜点默认版**（`DD41ZH_8M.bin`，默认关 CSM、直接开原生 ReBAR）；若使用老显卡、矿卡、无 GOP 显卡或不确定兼容性，请先选 **`[2]` 原版默认版**（`DD41ZH_DEF_8M.bin`，保留全部魔改功能但保持原厂默认开启 CSM，确保先安全点亮画面）。
> 3. **优先仅刷 8 MB BIOS 区**：推荐优先运行 **`FLASH_WINDOWS_DD41_BIOS_ONLY.bat`**（自动硬件预检、备份原片至 `BACKUP_BIOS_PRE_DD41.BIN`、8MB 硬拦截并在刷完自动 `fc /b` 回读校验），不动原厂 IFD/ME 与网卡 MAC，风险更低。

---

## 🚀 三步刷写与上手

### 第 1 步：一键刷入（Windows）

1. 将解压后的 `Angxun-X99-DD41-V1.0` 文件夹放到**纯英文短路径**下（例如 `D:\DD41\`）。
2. 右键 **`FLASH_WINDOWS_DD41_BIOS_ONLY.bat`** → **以管理员身份运行**（脚本会自动备份 `BACKUP_BIOS_PRE_DD41.BIN` 并校验 `8,388,608` 字节）。
3. 按提示输入 **`1`**（甜点默认版 `DD41ZH_8M.bin`）或 **`2`**（原版默认版 `DD41ZH_DEF_8M.bin`），FPT 提示确认时按 **`Y`**，刷完将自动执行 `fc /b` 回读比对。

> **备用方式**：如需写入完整 16 MB 镜像，可运行 **`FLASH_WINDOWS_DD41_FULL.bat`** 刷入 `DD41ZH.ROM`；DOS/FreeDOS 下可将文件复制到 U 盘根目录后运行 **`X_DD41.bat`** 并按 `Y`。

### 第 2 步：清 CMOS & 按需调降压

1. 刷写完成后关机断电清一次 CMOS，或重启进 BIOS 加载 **优化默认值（Load Optimized Defaults）** 并保存重启。
2. 此时 `超频功能总开关`、`大于 4G 地址解码`、`CSM 关闭`、`封装 C2 限制 / C3 关闭 / C6 关闭`、`PCH DMI ASPM 关闭`、`PCIe RP1~8 L1 关闭`、`MemTest 关闭` 均已默认生效，默认负压 `0 mV` 零风险起步。
3. 按需进入 **`Intel 平台设置 → 超频设置`** 调整（双路平台只需在菜单中设定一次，[`Dd41MpAll`](src/README.md) 会自动同步至两颗 CPU）：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 说明 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关；设为禁用则一键跳过 `A134C001` 与 `Dd41MpAll` 的全部写入 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或 `36` | `0` 自动解锁全核最高睿频；长时满载降温可手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / **`[-]`** | 建议从 `-50 mV` 起步做烤机稳定性测试（有效范围 `5–110 mV`，`5 mV` 步进） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` 或 `29`（默认 `0` = 自动上限） | 高负载下退 1~2 档可显著提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / **`[-]`** | 建议避免缓存降压过深报 WHEA（有效范围 `5–110 mV`，`5 mV` 步进） |
| `非核心 (Uncore) → 非核心电压偏移 / 偏移符号` | `0` ~ `30` / **`[-]`** | 零售 Xeon 若不支持 Domain 3 会被驱动安全跳过，不影响点亮 |
| `CPU C 状态控制 → 封装 C 状态限制 / CPU C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下轻重负载切换瞬间掉压冻屏 |
| `CPU C 状态控制 → 双路温控降频 (PROCHOT#)` | `Bidirectional (normal input response)`（已默认） | 保持双向 PROCHOT 正常响应 |
| `功耗限制 → 长时/短时功耗限制` | `220` / `250`（或按散热上探至 `300` / `350`） | 未启用或填 `0` 时驱动回退 `205 W / 230 W`；驱动自动钳位并保证 `PL2 ≥ PL1` |

> [!WARNING]
> 三路电压偏移的 **`偏移符号` 必须选 `[-]`**！驱动只处理负压，`[+]` 正压会被直接忽略（不会加压，也不会生效）。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第 3 步：开启 Win11 微码开关（仅 E5 v3 鸡血需要）

> 若你使用的是 **E5 v4 处理器**，无需运行微码旁路脚本，可跳过此步直接进系统验证。

1. 进入 Windows 后，右键以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`**，按 **`Y`** 启用微软签名微码旁路（**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**）。
2. 重启电脑，打开 **HWiNFO / CPU-Z / GPU-Z** 确认双路全核睿频、三路负压与 Resizable BAR 均已生效（无需运行 `ReBarState.exe`）。

---

## ❓ 常见问题与回退

- **Q：刷完后黑屏、进不去系统或一直进 BIOS 怎么办？**
  - 请先关机断电清一次 CMOS。
  - 若使用老显卡 / 矿卡 / 无 GOP 显卡导致关 CSM 后黑屏，请重刷并选择 **`[2]` 原版默认版**（`DD41ZH_DEF_8M.bin`），它默认保持 CSM 开启以便安全亮机。
  - 若进不了 Windows 而是回到 BIOS，通常是因为原系统盘为 **MBR 分区**而甜点版默认关闭了 CSM：可在 BIOS 中临时重新开启 CSM，或将系统盘无损转为 GPT 分区。
- **Q：BIOS 里「大于 4G 地址解码」下面找不到单独的 Resizable BAR 开关，GPU-Z 显示 Disabled 怎么办？**
  - 本板原厂 `Setup` 无独立 ReBAR 字段，本版采用**单开关原生 ReBAR 设计**：将 ReBAR 直接绑定到 `大于 4G 地址解码`（`Above 4G Decoding`），菜单里没有单独 ReBAR 选项**属于正常设计**！
  - 请确认 BIOS 中 `大于 4G 地址解码` 为 `启用`、`CSM` 为 `禁用`、系统盘为 GPT 分区且显卡/驱动支持 ReBAR（无需运行 `ReBarState.exe`）。
- **Q：怎么回退到刷机前或官方原厂底包？**
  - **回退到刷机前备份（推荐）**：以管理员身份打开命令行进入套件目录，使用自动生成的备份文件执行 `fptw64.exe -f BACKUP_BIOS_PRE_DD41.BIN -bios`。
  - **回退到官方原厂底包**：将 [`bak/X9D41005.bin`](bak/X9D41005.bin) 复制到套件根目录并执行 `fptw64.exe -f X9D41005.bin`。
  - **还原 Win11 原版 Intel 微码**：再次运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 **`R`** 即可一键无损恢复。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于昂迅官网 **X99-DD41 V1.0** 原厂套件（`X99DD41V1.0_005_2024-6-2`，`EFI\ROM\X9D41005.bin`，`$FID = X9D41005`，SMBIOS `INTEL / X99-DD41 / V1.0 / MB-202406022024`，BIOS 日期 `06/02/2024`）深度定制，完整保留原厂 IFD/ME、SMBIOS/DMI、TPM 1.2/2.0 协议栈与内存/PCIe 原厂调校参数。

### 一、核心架构与魔改特性

1. **原厂基底 + 完整保留 IFD/ME/DMI/SMBIOS 静态表**：
   - `DD41ZH.ROM` 前 8 MB（Flash Descriptor / IFD + Intel ME）与官网原版 `X9D41005.bin` 逐字节一致；
   - 后 8 MB BIOS 区完整保留原厂 `DAF4BF89` SMBIOS 静态数据（`INTEL / X99-DD41 / V1.0 / MB-202406022024`，逐字节未改动）与全部原厂 UEFI 驱动，并随附官方原版 `fparts.txt`（9,290 字节）。
2. **中英对照与批注菜单 + 同源 16px 点阵字库**：
   - 基于原厂英文 `AMITSE`（169 条）、`Setup`（975 条）与 `Platform`（5,721 条）完整汉化，右栏帮助首行置顶 `[Original English Name]` 英文原名对照，并在超频、调压、C-State、Above 4G、ReBAR、CSM、ASPM 等关键选项补充 **`[本固件]`** 实际生效说明；
   - 在保留原厂 `AMITSE` 执行代码的前提下嵌入同源 `SimSun 16px` 1bpp 点阵字库（`103` 窄 + `814` 宽，共 `917` 字形），经校验覆盖全部 3 个模块全部词条，**全固件 0 缺字**、0 空白点阵、0 机翻黑名单命中。
3. **`A134C001` v5 + `Dd41MpAll` 双路全动态菜单联动鸡血与三路负压引擎**：
   - 精准匹配 X99-DD41 专属 `IntelSetup` 结构体（**`DataSize = 0x17EC`**，实测偏移见下表），主引擎注入至 `FV_MAIN`（GUID `A134C001-0001-4C34-9A00-000000000001`，8M 镜像偏移 `0x3C5E10`，即 `FV_MAIN` 内相对 `0x334E10`），并内置双路同步伴随驱动 `Dd41MpAll`（GUID `425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E`，8M `0x3C8A70`，紧随其后），两者均含 `0x13 DXE_DEPEX`、无尾填充精确 `FFS.Size` 及低基址可重定位 `PE32`；
   - 两个驱动共用 **`VariableWriteArch AND CpuCsrAccess`** 依赖（`02 f63f5e66cc46d4119a380090273fc14d 02 5f836700509a3a438cbb852078197814 03 08`），保证 `Dd41MpAll` 严格排在 `A134C001` 之后、`ExitPmAuth` 锁死之前派发；
   - **IA / CLR / SA 三路 `[-]` 负压**：动态读取 `Core / CLR / Uncore Voltage Offset` 与 `偏移符号`，独立写入 `MSR 0x150` Plane 0 / Plane 2 / Plane 3（Domain 3 先以 `0x80000310` 探测、仅 `DL == 0` 时写 `0x80000311`）；仅处理负压，有效范围 `5–110 mV`，每次访问前后轮询 `bit 63 RUN_BUSY`；
   - **SDM 标准微码门控**：`wrmsr(0x8B,0) → cpuid(1) → rdmsr(0x8B)`，仅当 `CPUID == 0x000306F2` 且 `MSR 0x8B == 0` 时执行全核睿频解锁；插 E5 v4 时自动跳过倍频解锁、仅保留动态调压；
   - **PL1/PL2「IFR 优先 + 安全兜底」**：读取 `Long Pwr Limit Ovrd`/`Long Dur Pwr Limit` 与 `Short Dur Pwr Limit En`/`Short Dur Pwr Limit`，`0`/未启用时回退 `205 W / 230 W`，并钳位 `PL1 ≤ 300 W`、`PL2 ≤ 350 W` 且保证 `PL2 ≥ PL1`；对 `MSR 0x610` 执行 RMW（保留 `Tau/Clamp`，**绝不置位 `bit 63 Lock`**）；同步 RMW Socket 0 的 PCU CSR `0x0A0040E8` / `0x0A0040EC`（**禁设 `0x0A0040EC[31]`**）；
   - **`PpmInitialize` (`3FFCAE95`) 3 处补丁解耦**（与 `Angxun-X99-P8D3` / `Jingsha-X99-8D3` 发布版完全一致的 5 字节）：
     * `+0x1FA0`：`jb` → `jmp`，令 `PpmInitialize` 永不置位 PCU `0x0A0040EC[31]` 锁位；
     * `+0x3003`：`jae` → `nop; jmp`，跳过对 `MSR 0x610` 的 PL1/PL2 重编程（不再被 `MSR 0xCE[29]` 门控左右）；
     * `+0x32D2`：`jae` → `nop; jmp`，跳过对 PCU CSR `0x0A0040E8/EC` 的重编程；
     确保 DXE 阶段 `A134C001`/`Dd41MpAll` 写入的功耗墙不会被 BDS 阶段覆盖；
   - **双路同步时机**：`Dd41MpAll` 在 `EfiDriverEntry` 立即尝试 `EFI_MP_SERVICES_PROTOCOL`；若 `CpuDxe` 尚未安装，则对 `…3D08`（AMI，本固件 16 处）与 `…3C08`（EDK2，本固件 0 处）**双 GUID 注册 `RegisterProtocolNotify`**，在 `ExitPmAuth` 之前完成 Socket 1 的 `MSR 0x150` / `0x1AD..0x1AF` / `0x620` / `0x610` / `0x194` 同步，并保留 `ReadyToBoot` 兜底与终态遥测；单路平台按 `Package == 1` 直接跳过；
   - **诊断变量**：`Dd41Dig`（1 字节）与 `Dd41Log`（硬件 MSR 前后对照遥测），`Dd41Dig = 0x11` 表示双路均已同步成功（详见 [`src/README.md`](src/README.md)）。
4. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插）**：
   - 从 `FV_BB` 微码容器（`17088572`，`FV[2]` @ `0xE93888`）中**仅彻底移除 `0x000306F2` rev `0x0000003D`**（Haswell-EP 正式版微码，`0x8400` 字节），剩余 `0x000306F1`（`0x80000013`）、`0x000406F0`（`0x00000014`）、**`0x000406F1` rev `0x0B000038`（Broadwell-EP E5 v4 正式版）** 按 2 KB 边界紧凑前移，末尾 `MPDT` 尾表原位完整保留；
   - 同步更新 `FIT`（`0xD90000`）内 **`Type == 0x01`** 的 3 条微码指针（`0xFFE938A0` / `0xFFE9C0A0` / `0xFFEA3CA0`），第 4 槽填 `0x7F` 空槽；**未触碰** `Type 0x02 / 0x07 / 0x08 / 0x0A` 非微码条目；原厂 `FIT[0].C_V == 0`，故按原厂约定不重写 FIT 头元数据；
   - `FV[1]`（`0xB20EC8`）内的第二个 `17088572` 容器为全 `0xFF` 空占位（含 `MPDT`），无 `0x306F2` 可移除，保持原样。
5. **原生 Resizable BAR（免 `ReBarDxe` 与 `ReBarState.exe`）**：
   - **重要说明**：原厂 `PciBus`（`3C1DE39F`，原厂 PE `68,832` 字节）经反汇编逐指令比对，**不含** PCIe ExtCap `0x15` Resizable BAR 枚举/编程逻辑（相较同源 `X99-DD31` 的 `PciBus` 恰少一个 `0x1A8` 字节的 ReBAR 函数与 `0x45` 字节的挂接点），且 `Setup` 中**没有独立的 `Re-Size BAR Support` 字段**；
   - 因此按 Skill「同源移植」路径，移植**同厂同源** `Angxun-X99-DD31` 的原生 ReBAR `PciBus`（PE `69,376` 字节），并对其 `GetPolicy` 做**指令级重定位**：`Setup` 结构体长度 `0x7E → 0x7D`，`33` 处 `[rsi+offset]` 字段读取按「DD41 = DD31 去掉 `0x49` 一个字节」整体 `-1` 平移，并把 `Re-Size BAR Support` 的读取直接绑到 **`Setup[0x0048] Above 4G Decoding`**；
   - 效果：BIOS 菜单中「大于 4G 地址解码」下方**没有独立 ReBAR 选项属正常设计**，只需 `Above 4G Decoding = Enabled`（已默认）即自动启用 Resizable BAR，清 CMOS 不失效，**无需再运行 `ReBarState.exe`**；进系统用 GPU-Z / HWiNFO 即可确认。
6. **解锁隐藏超频与内存菜单（`Platform` IFR）**：
   - `OverClocking Feature`（Form `0x03F0`）：前置 `SUPPRESS_IF` 内 `EQ(qid 0x13FF, 0x0000)` → `0x00FF`（永不成立），至强非 K 处理器也可进入完整核心/环形总线倍频与调压菜单；
   - `Page Policy`（`0x007D`）与 `Memory Training`（`0x007E`）：同一 `SUPPRESS_IF TRUE (0x46 02)` → `FALSE (0x47 02)`；
   - `XE Ratio Limit`（`0x0381`）：`SUPPRESS_IF TRUE` → `FALSE`；
   - `Memory Timings & Voltage Override`（`0x0081`）：原厂 `Memory Configuration`（`0x0004`）内**已直接可达（`SUPPRESS_IF` 为 NONE）**，因此**未插入任何 `EFI_IFR_REF`**，`$SPF`（`FE612B72`）内的 IFR 偏移指针保持原厂值、无需平移。
7. **四处开箱即用默认值全同步**（`FV_NVRAM StdDefaults` + `9221315B` + `FE612B72 ($SPF)` + `Setup`/`Platform` IFR）：
   - `OverClocking Feature = Enabled`（`0x163F = 1`）、`Overclocking Lock = Disable`（**反向逻辑 `0x13FD = 1`**）
   - `CPU C State = Enable`（`0x0069 = 1`）、`Package C State limit = C2 state`（`0x006C = 1`）、`CPU C3 report = Disable`（`0x006D = 0`）、`CPU C6 report = Disable`（`0x006E = 0`）
   - `Above 4G Decoding = Enabled`（`Setup 0x0048 = 1`）、`CSM Support = Disabled`（`Setup 0x0074 = 0`）、`ACPI Sleep State (S3) = Suspend Disabled`（`Setup 0x002A = 0`）
   - `PCH DMI ASPM = Disabled`（`0x01B5 = 0`）、`PCIe Root Port 1~8 L1 Substates = Disabled`（`0x0281..0x0288 = 0`）、`MemTest = Disable`（`0x11EF = 0`）、`Command Timing = Auto`（`0x1245 = 0`）、`Bi-directional PROCHOT# = Bidirectional (normal input response)`（`0x13C8 = 2`）
8. **原版默认版（`DD41ZH_DEF_8M.bin` / `DD41ZH_DEF.ROM`）**：
   - 完整保留全部魔改功能（中英对照与批注界面 + SimSun 16px 字库、`A134C001`/双路调压、微码精简、原生 ReBAR、隐藏菜单解锁与品牌印记），同时将四重默认存储**全量恢复为原厂默认设置**（默认开启 CSM、关闭 Above 4G/ReBAR 等），专为**关闭 CSM 后无法显示的老显卡 / 无 GOP 显卡**提供开箱兼容。
9. **`SnowMod-X99BIOS` 三层品牌印记**：
   - **Setup 界面**：`AMITSE.efi` PE `.text` 内两段硬编码 UTF-16LE 常量串原位覆写为 `SnowMod-X99BIOS | Aptio Setup Utility (C) %04x AMI` / `SnowMod-X99BIOS | Aptio V %x.%02x.%04x (C) %04x AMI`（保留 `%04x`、`%x.%02x.%04x` 占位符，尾部 `0x00` 补齐），并重算 PE CheckSum；`AMITSE #23` 开机提示改为 `SnowMod-X99BIOS | 按 <DEL> 进入 BIOS，按 <F7> 进入启动菜单`；`Setup Main` 的 `BIOS Version` 运行期由 SMBIOS Type 0 显示 `SnowMod-DD41-V1.0`；
   - **系统内 SMBIOS**：注入 `SnowModBrandDxe`（`5A90D301-99B1-4C53-A100-536E6F774D6F`，DEPEX 依赖 `EFI_SMBIOS_PROTOCOL`），在 `ReadyToBoot` 通过 `GetNext + UpdateString` 更新 Type 0 Str 1/2/3、Type 1 Str 2/3、**Type 2 仅 Str 3**（保留原厂 `INTEL / X99-DD41` 厂商与型号）与首条 Type 11；`DAF4BF89` 静态表逐字节未改动；
   - **开机 Splash Logo**（`7BB28B99`）：原厂为 `568×151`、`4bpp` BMP（`43,002` 字节）；经与 `Angxun-X99-P8D3` 对比确认其原厂 Logo 与本板**完全一致**（MD5 `72dfdd793d0eed3ca1aeb5fd42dae2f6`），故直接复用 `P8D3ZH.ROM` 中同分辨率/同调色板的 SnowMod 品牌 Logo（MD5 `7f8ba5f632b3c1f0a262b213ae31eea5`）原位替换，像素格式零风险，LZMA 重封装后 FFS `3,536 → 3,856` 字节。
10. **Windows 11 24H2 / 25H2 微软签名级微码安全旁路 (`WIN11_MCUPDATE_TOGGLE.bat`)**：
   - 原位使用微软原生 WHQL 签名的 `mcupdate_AuthenticAMD.dll` 占位替代 `mcupdate_GenuineIntel.dll`（自动双备份并恢复 `TrustedInstaller` 权限），避免直接删/改名触发 Win11 签名自检开机修复循环。

### 二、实测 `IntelSetup` 偏移（`DataSize = 0x17EC`）

由 `Platform` (`ABBCE13D`) IFR 表单包逐项解析，并由 `A134C001` / `Dd41MpAll` 共用：

| 变量 / IFR 提示 | `VarOffset` | 宽度 | 说明 |
| :--- | ---: | ---: | :--- |
| `OverClocking Feature`（超频功能总开关） | `0x163F` | 1 | `1 = Enabled` 才执行任何 MSR 写入 |
| `Overclocking Lock`（超频锁定） | `0x13FD` | 1 | **反向逻辑**：`1 = Disable`（解锁） |
| `Core Max OC Ratio`（核心最大超频倍频） | `0x1661` | 1 | `0` = 自动读取熔丝最高睿频 |
| `Core Voltage Offset`（核心电压偏移） | `0x1665` | 2 | mV，仅接受负压 `5–110` |
| `Offset Prefix`（核心偏移符号） | `0x1667` | 1 | `0 = [+]`、`1 = [-]` |
| `CLR Max OC Ratio`（环形总线最大倍频） | `0x169C` | 1 | `0` = 自动 |
| `CLR Voltage Offset`（环形总线电压偏移） | `0x16A0` | 2 | mV，仅接受负压 `5–110` |
| `Offset Prefix`（CLR 偏移符号） | `0x16A2` | 1 | `1 = [-]` |
| `Uncore Voltage Offset`（非核心/系统代理偏移） | `0x16A5` | 2 | mV，仅接受负压 `5–110`（Domain 3） |
| `Offset Prefix`（SA 偏移符号） | `0x16A7` | 1 | `1 = [-]` |
| `CLR Min Ratio`（环形总线最小倍频） | `0x17C8` | 1 | `0x0C` = Auto |
| `Long Pwr Limit Ovrd`（长时功耗限制手动指定） | `0x13D8` | 1 | `1 = Enable` |
| `Long Dur Pwr Limit`（长时功耗限制 PL1） | `0x13D6` | 2 | 瓦，`0` = 出厂熔丝值 |
| `Short Dur Pwr Limit En`（短时功耗限制启用） | `0x13DC` | 1 | `1 = Enable` |
| `Short Dur Pwr Limit`（短时功耗限制 PL2） | `0x13DD` | 2 | 瓦 |

`Setup` 变量（`DataSize = 0x7D`）关键项：`ACPI Sleep State = 0x002A`（2 字节）、`Above 4G Decoding = 0x0048`、`CSM Support = 0x0074`。

`Platform` 其他关键项：`CPU C State = 0x0069`、`Package C State limit = 0x006C`、`CPU C3 report = 0x006D`、`CPU C6 report = 0x006E`、`PCH DMI ASPM = 0x01B5`、`PCIe RP1~8 L1 Substates = 0x0281..0x0288`、`MemTest = 0x11EF`、`Command Timing = 0x1245`、`Bi-directional PROCHOT# = 0x13C8`。

### 三、双路诊断变量

刷入后可在 UEFI Shell 中执行：

```text
dmpstore -guid 425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E
```

| `Dd41Dig` | 含义 |
|---|---|
| `0x01` | 两个 MP Services GUID（`…3D08` / `…3C08`）均探测失败 |
| `0x02` | 单路平台 / 仅 1 个 Package（按设计跳过） |
| `0x03` | `GetNumberOfProcessors` / `WhoAmI` / `GetProcessorInfo` 失败 |
| `0x04` | `IntelSetup` 不可读或超频总开关为关 |
| `0x05` | 无需同步（非未锁微码 CPU 且三路负压均为 `0 mV`） |
| `0x10 + n` | **正常**：已在 n 个远端 Package 上完成写入（双路应为 `0x11`） |

`Dd41Log` 记录阶段、是否被 `OC_LOCK` 跳过、BSP 与 Socket 1 写入前后 `0x1AD`/`0x610`/`0x194`、`ReadyToBoot` 终态读数以及 Socket 1 PCU CSR 的 `0x0A0040EC`/`0x0A0040E8` 与镜像写入结果。

### 四、已知风险与工程说明

1. **未实机测试**：`A134C001` / `Dd41MpAll` 的 `IntelSetup` 偏移、`PpmInitialize` 补丁偏移与 `PciBus` `GetPolicy` 重定位均由本底包实测字节推导，并已通过全部容器/PE/FFS/FV 校验，但尚无实机 `Dd41Dig` 反馈。
2. **`PciBus` 为同源移植**：替换为 `Angxun-X99-DD31`（同厂同代码树）的原生 ReBAR 构建。若刷入后出现 PCIe 枚举异常或 POST 卡 `9A`，属移植不兼容，可回退原厂 [`bak/X9D41005.bin`](bak/X9D41005.bin) 后仅保留 8 MB 区内的其余魔改（此时 ReBAR 不可用）。
3. **`PpmInitialize` 补丁与 `Angxun-X99-P8D3` / `Jingsha-X99-8D3` 完全同源**：两处 `jae → nop; jmp` 会让 `PpmInitialize` 不再重编程功耗墙，因此 `A134C001`/`Dd41MpAll` 未运行时（如 `超频功能总开关 = 禁用`）功耗墙保持原厂上电默认值，属预期行为。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Angxun-X99-DD41-V1.0/
├─ DD41ZH_8M.bin                       # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ DD41ZH_DEF_8M.bin                   # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ DD41ZH.ROM                          # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ DD41ZH_DEF.ROM                      # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_DD41_BIOS_ONLY.bat    # Windows 首选：UAC 提权 + 硬件预检 + 备份 + 8MB 硬拦截 + 仅刷 BIOS 区 + fc /b 回读校验
├─ FLASH_WINDOWS_DD41_FULL.bat         # Windows 备用：UAC 提权 + 16MB 整片备份与刷写
├─ X_DD41.bat / X_DD41_NOBACKUP.bat    # DOS/FreeDOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat           # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                           # 本说明文档
├─ src/                                # A134C001 / Dd41MpAll / SnowModBrandDxe 源码与 .efi
└─ bak/
   └─ X9D41005.bin                     # 昂迅官方原厂 X99-DD41 V1.0 (2024-06-02) 底包备份（16MB）
```

| 文件 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`DD41ZH_8M.bin`** | 8,388,608 | `3f3caf6d860d6e0e6865f3e7fa1541bb` | `dab9d4f600d03ad0d3597402f7b43db5e8a0ce0ff31c54cc99c2ddeea691500f` |
| **`DD41ZH_DEF_8M.bin`** | 8,388,608 | `38145f74e6df963570a8220d512b66d4` | `c04ee7e0c171f725e038da254a180ae3a0f645e92bc002512a0c9bacf6ad95ae` |
| **`DD41ZH.ROM`** | 16,777,216 | `af75cbfa6aefbc58a7074510804a40d5` | `0a94876b7d048cb812fa82cf740c543ca42c66e1eb16bc457fd2394f0bf0a7c4` |
| **`DD41ZH_DEF.ROM`** | 16,777,216 | `c2d292772537a305a06704bc85801765` | `7631f128d8c8a3c83087ad2a5a58db585b4e852f5f0116de67dce10b725efa5f` |
| [`bak/X9D41005.bin`](bak/X9D41005.bin) | 16,777,216 | `cb34f9dc34092d180e87054992324e1a` | `2d85edcbde64d7b8e9b0371b725b41ca1b87895052b6fcc14a459ba289b281d9` |
| `src/A134C001.efi` | 11,776 | `a0e2b2105d375847a718f508d7282594` | `ab243fb10986bdc512910098fe03968fad5e5d7065ebd299fa308f536d24d7d9` |
| `src/Dd41MpAll.efi` | 7,680 | `80dc7cca3f56d166ecc4e1d70d98c5f0` | `c3494911dbce8175c30747a22987feb18efefc7d7ea2c386e0f98f23fb856e6d` |
| `src/SnowModBrandDxe.efi` | 4,096 | `d90d39a3efdb3f7613e94333b0b6d86c` | `d72320d23c9298d2467d4c0181c6688a6e4e31fac3a7ef952a3cdaa8db82f1e2` |
| `fparts.txt` | 9,290 | `5db816980d2544868d6ce050d62a67e7` | `bdfa0e3bcb17185892978d563055ae3e3f2cb3548b080cc7ef78e06b92363c96` |
| `fpt.exe` | 688,816 | `ba1f937958ddf06165b5323332b86414` | `96f4785b1488b9b2dbe7a33aa32fcadceb79ef7f28d0296bb183355fc002598b` |
| `fptw64.exe` | 1,325,016 | `7ca20261da7995b382c11a15b2171553` | `b7e942e903f5f6bba84c3e9294edc8cc097c1173ca249a41a4cca1ab9e15a697` |
| `idrvdll32e.DLL` | 61,952 | `daf7e1330087bf1093bd307a4bffd36f` | `65a34921ede066338d9717ddfa134b54294bb81509d40061d2f4bc441fc392c5` |
| `pmxdll32e.DLL` | 114,176 | `1891b27af49e866e290a0441c7dc00e9` | `1882c65036142fee6b89042e2b7bf383aaa8e151b65942f5b74c03ab5cc4e5f9` |

镜像内部关键落点（**8 MB 镜像相对偏移**，即 `ROM 偏移 - 0x800000`）：`A134C001` FFS `0x3C5E10`、`Dd41MpAll` FFS `0x3C8A70`、`SnowModBrandDxe` FFS `0x3CA8D0`（各自 8 字节对齐、`FFS.Size` 精确无尾填充）。

</details>
