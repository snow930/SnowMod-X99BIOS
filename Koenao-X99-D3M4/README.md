# 科脑 KOENAO X99-D3M4（定制版 BIOS）

> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `backups/` 和 `logs/`。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **原版默认版（`_DEF`）** | `D3M4ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点默认版** | `D3M4ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：科脑 KOENAO X99-D3M4（单路 LGA2011-3，DDR3，`$FID = X99M4005`，`03/06/2024`，非 C612 8 系桥 ME `9.1.x` / `PCHSTRP0 = 0x0020D783`，16 MB SPI Flash）；**严禁与 8 MB 的 [`Koenao-ZX-X99D3M-V1.21`](../Koenao-ZX-X99D3M-V1.21/)（`$FID = 99D3M006`）或 DDR4 批次 [`Koenao-ZX-X99D4M4-V1.11`](../Koenao-ZX-X99D4M4-V1.11/) / [`Koenao-X99D4M4`](../Koenao-X99D4M4/)（`$FID = X99M4003` / `X99M4004`）混刷！**
> **验证状态**：✅ 社区已实测（B 站玩家 [米咻丶](https://www.bilibili.com/video/BV1mQCqz5ExC#reply322710423329)、[新时代的废弃物](https://www.bilibili.com/video/BV1mQCqz5ExC)（ReBAR 已启用）与 [起笔就很愁](https://www.bilibili.com/video/BV1mQCqz5ExC) 均反馈刷入运行正常；同时已补齐 `fparts.txt` 中的 `FM25W128` 16MB 芯片定义，已完成全部 FV/FFS 校验和、LZMA 回环、SimSun 16px 零缺字点阵、四重默认存储同步、原厂 IFD/ME 逐字节一致性校验与 `capstone` 反汇编审计）
>
> [Discussion #51](https://github.com/snow930/SnowMod-X99BIOS/discussions/51) — Yuexiq 使用 E5-2698B v3、P104-100 和 R5 340X，刷入 `D3M4ZH_DEF_8M.bin` 后一次点亮，全核 3.4 GHz，ReBAR 未开启。
> **快速入口**：[📦 下载整合刷写包（Release Zip）](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D3M4/X99-D3M4-flash-kit.zip) · [📄 官方原厂底包备份](bak/X99D3M4_dump.bin)

本定制版 BIOS 基于科脑 **X99-D3M4** 原厂 16 MB 固件 [`bak/X99D3M4_dump.bin`](bak/X99D3M4_dump.bin)（`$FID = X99M4005`，BIOS 版本 `5.11` / 日期 `03/06/2024`）深度打造，提供**中英对照与批注菜单、E5 v3 全核鸡血与三路独立降压、原生 Resizable BAR 开箱启用以及完整隐藏内存时序解锁**，同时完整保留原厂 IFD/ME 与硬件驱动。

---

## ✨ 刷完能带来什么？

- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置 `SimSun 16px` 点阵字库，0 缺失字形、清晰不乱码。
- **E5 v3 全核鸡血 + 三路独立降压降温**：注入 `A134C001` v5.6 + `A134S3Pei` v5.6 驱动（并**保留原厂未改动 `PpmInitialize`**，与同源 `D4M4 V1.11/V1.13` 一致以防 8 系桥黑屏/重启），自动解锁全核最高睿频，并可在 BIOS 内直接调节 Core / Ring / SA 负压与倍频限制，告别频繁拆机重刷。
- **原厂原生 Resizable BAR 开箱即用（无需 `ReBarState.exe`）**：保留并直接启用原厂原生 `PciBus` ReBAR 支持，甜点版默认已开启 `Above 4G` 与 `Re-Size BAR Support` 并关闭 `CSM`。
- **隐藏超频与 `0x0081` 内存时序全面解锁**：开放原厂隐藏的超频子菜单与原本不可达的 `Memory Timings & Voltage Override` 菜单，可自由微调内存时序与电压。
- **精准微码清理 & 稳态预设**：仅移除末条 `0x000306F2` 微码并保留 E5 v4 `0x406F1` 支持与 `MPDT`，默认启用 C0/C1 封装限制与防掉压配置。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **核对主板型号与硬件版本**：请务必确认主板为 **科脑 KOENAO X99-D3M4（单路 LGA2011-3，DDR3，`$FID = X99M4005`，`03/06/2024`，8 系桥 `PCHSTRP0 = 0x0020D783`，16 MB SPI Flash）**；**严禁与 8 MB 的 `ZX-X99D3M V1.21`（`99D3M006`）或 DDR4 批次 `ZX-X99D4M4 V1.11/V1.13`（`X99M4003`/`X99M4004`）混刷！** 本固件已获 **✅ 社区已实测**（B 站 3 位玩家实机刷入成功，含 ReBAR 启用与完整调优选项验证；2026-12-31 已针对部分反馈的黑屏/过自检不亮屏问题按 `FV_MAIN` 零挪动 `PAD (0xF0)` + 原厂 `PpmInitialize` + `v5.6` 重建加固），刷写前仍请保证供电稳定，并建议提前留存备份或准备编程器。
> 2. **按显卡新旧选择 `[1]` 甜点默认版或 `[2]` 原版默认版（`_DEF`）**：运行刷写脚本时需交互选择版本——**现代支持 UEFI GOP 的显卡请选 `[1]` 甜点默认版**（默认关闭 CSM、开启 Above 4G / Re-Size BAR 与调优参数）；**老显卡 / 无 GOP 亮机卡请选 `[2]` 原版默认版（`D3M4ZH_DEF_8M.bin` / `D3M4ZH_DEF.ROM`）**，它会恢复默认开启 CSM、关闭 Above 4G/ReBAR 以防黑屏，同时完整保留中英对照与批注界面、鸡血调压、微码精简、原生 ReBAR 与菜单解锁等全部魔改功能。
> 3. **优先使用仅刷 8 MB BIOS 区脚本**：Windows 下强烈推荐优先运行 **`一键刷写BIOS.bat`**，只更新 8 MB BIOS 区域，完全不动原厂 IFD 与 Intel ME 分区，安全性最高。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 原版默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。
> 5. **套牌机型与内存兼容提示（铭穗 X99M-V5-PLUS-D3）**：本板存在套牌/换牌版本 **铭穗（MSEOI）X99M-V5-PLUS-D3**（BIOS 同源）。**实测确认（2027-01，该套牌机型实机）**：1 / 2 / 3 条内存均可正常点亮并稳定运行（`DIMM_A1 + DIMM_B1` 双通道组合已验证），**插满 4 条必定卡死在开机自检（POST）**；该问题在原厂/鸡血固件（`X99M4004`）与本套件甜点版（`X99M4005`）上均复现，**与 BIOS 版本无关，属于主板硬件层面的内存兼容限制**——**日常使用请最多插 3 条，切勿插满 4 条**。首次点亮、刷写 BIOS 或清 CMOS 后，建议先只插 1 条内存完成自检与刷写，确认稳定后再逐条加回。

---

## 🚀 三步刷写与上手

### 第一步：刷入固件
- **Windows 推荐方式（仅刷 8 MB BIOS 区）**：将解压后的 `Koenao-X99-D3M4` 目录放到**纯英文短路径**下（如 `D:\D3M4\`），右键 **`一键刷写BIOS.bat`** → **以管理员身份运行**。脚本会自动硬件预检、将当前 BIOS 区备份为 **`backups/<run>-bios.bin`**，根据你的选择（`[1]` 或 `[2]`）写入镜像并执行 `fc /b` 回读校验（FPT 提示时按 **`Y`**）。
> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。

### 第二步：清 CMOS 并按需调节降压 / 倍频
1. 刷写完成后关机断电清 CMOS，或进 BIOS 按 **`F3`** 加载优化默认值并按 **`F4`** 保存重启。
2. 此时超频总开关、原生 ReBAR（`Above 4G` / `Re-Size BAR`）、纯 UEFI 与 C0/C1 封装限制均已甜点版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`、`C0/C1`（`_DEF` 保持 `0 mV` 原厂默认）。
3. 如需降压降温或手动限频，进入 **`Intel 平台设置 → 超频设置`** 参考下表微调：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 通俗说明 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | `0` 自动解锁全核最高睿频；长时满载降温可按需手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / `[-]` | 建议从 `-50 mV` 起步烤机测试（`5 mV` 步进） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / `[-]` | 避免缓存降压过深报 WHEA（`5 mV` 步进） |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / `[-]` | 运行前先探测 `0x80000310`，零售步进屏蔽 Domain 3 时自动安全跳过 |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C0/C1 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **调整电压偏移时，下方`偏移符号`必须选择 `[-]`（负压降压）！填写 `[+]` 无效。**

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告（必读）**：`v5.6` **甜点版**默认已开启 `PL1 Ovrd = 启用`、`PL1 / PL2 = Auto`（按 CPU 出厂熔丝 TDP **`1.2x / 1.4x`** 运行）、`长期功耗时间窗口 (PL1 Tau) = 56s`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV` 与 `C0/C1`；**`_DEF` 伴随版默认关闭 `OverClocking Feature`（跳过 `A134C001` 调压/功耗墙覆写，等效原厂供电功耗行为，`0 mV`、`Tau = 1s`）**。**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，建议将 `PL1 Tau` 调回 `1s` / 关闭 `PL1 Ovrd`（或改刷 `_DEF` 版），严禁盲目拉高瓦数或关闭 SVID 通信长时间烤机，以免烧毁供电！**

### 第三步：按需开启 Windows 10/11 微码安全旁路
- 先用 **CPU-Z / HWiNFO** 检查全核睿频（鸡血）是否已生效：**已生效则无需运行**（实测开启微码旁路可能导致内存延迟增加约 `11–12 ns`）；仅当鸡血未生效时，再右键以管理员身份运行 [`微码开关工具.bat`](微码开关工具.bat) 按 **`Y`** 启用微软签名微码旁路并重启（随时可再次运行按 **`R`** 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win10/11 会进开机修复蓝屏循环）。若使用 E5 v4 或 Linux / ESXi 宿主机可跳过本步。
- 本版采用原生 `PciBus` Resizable BAR，**无需运行 `ReBarState.exe`**，进系统直接用 GPU-Z 查看 `Resizable BAR` 状态即可。

---

## ❓ 常见问题与回退

| 现象 | 常见原因 | 处理方式 |
| :--- | :--- | :--- |
| 刷完一直进 BIOS、进不了系统 | 误刷甜点版（关 CSM），但原盘是 **MBR 分区** | **先关 `大于 4G 地址解码` 与 `Resizable BAR 支持`** → 开 **`CSM 兼容支持`** → **`存储`** 改 `传统模式 (Legacy)`（**`视频`** 保持 `UEFI` 防乱码）→ 保存重启；或直接改刷 **`D3M4ZH_DEF_8M.bin`** |
| 进系统变 `640×480` / `Microsoft 基本显示适配器` / 黑白屏 | `R9 390` 等老卡与甜点版 `Above 4G` / `ReBAR` 冲突，或未装驱动 | 进 BIOS 关 **`大于 4G 地址解码`** 与 **`Resizable BAR 支持`**（或改刷 **`D3M4ZH_DEF_8M.bin`**）并重装显卡驱动；黑白屏顺手按 `Win + Ctrl + C` |
| 刷完开机黑屏 / 无画面 | 老显卡 / 矿卡无 UEFI GOP 支持 | 清 CMOS 或换亮机卡进系统改刷 **`D3M4ZH_DEF_8M.bin`** |
| 进 BIOS 全屏乱码 | `CSM 视频 = 传统 (Legacy)` 下开了 `Above 4G` | 断电清 CMOS 恢复；切勿两者同开 |

- **Q：刷完开机黑屏、进不去系统或老显卡不显示怎么办？**
  - 甜点默认版默认关闭 `CSM` 并开启 `Above 4G` / `Re-Size BAR`，部分老显卡或无 UEFI GOP 固件的亮机卡无法在纯 UEFI 模式下点亮显示。
  - 可清 CMOS 或暂换支持 UEFI 的显卡进 BIOS 开启 `CSM 兼容支持`；也可以重刷时选择 **`[2]` 原版默认版（`D3M4ZH_DEF_8M.bin` / `D3M4ZH_DEF.ROM`）**。
- **Q：进系统后 GPU-Z 显示 `Resizable BAR: Disabled` 怎么办？**
  - 请确认使用的是甜点默认版，并进入 BIOS 检查 `大于 4G 地址解码 (Above 4G Decoding)` 与 `Re-Size BAR Support` 均为 **`启用`**，且 `CSM 兼容支持` 为 **`禁用`**。
  - 同时请确认显卡本体与显卡驱动支持 Resizable BAR，且系统盘为 GPT 分区纯 UEFI 模式启动（无需运行 `ReBarState.exe`）。
- **Q：怎么回退到刷机前或官方原厂底包？**
使用 一键刷写BIOS.bat 的 R 恢复已校验的本机 BIOS 备份。
  - **回退到官方原厂底包**：将 [`bak/X99D3M4_dump.bin`](bak/X99D3M4_dump.bin) 复制到同级目录并执行 `fptw64.exe -f X99D3M4_dump.bin`（或用编程器刷回）。
  - **恢复 Windows 原版 Intel 微码**：再次以管理员身份运行 **`微码开关工具.bat`** 按 **`R`** 即可无损还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

1. **原厂基底完整保留（IFD / ME / SMBIOS / 硬件驱动）**
   - `D3M4ZH.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，IFD + Intel ME）与 [`bak/X99D3M4_dump.bin`](bak/X99D3M4_dump.bin)（`$FID = X99M4005`，BIOS 版本 `5.11` / 日期 `03/06/2024`）逐字节一致；
   - 完整保留原厂 `DAF4BF89` SMBIOS Type 2 厂商/型号，`SnowModBrandDxe` 仅在 `ReadyToBoot` 更新 BIOS Brand/Version（`SnowMod-D3M4-v5.6`）与 Type 2 Version。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   - 完整汉化 `AMITSE`、`Setup` 与 `Platform` 核心交互菜单，注入 **897 字形**（103 半角 + 794 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中**。
3. **`A134C001` v5.6 + `A134S3Pei` v5.6 全动态鸡血 + 三路负压 + PCU CSR RAPL 同步 + 原厂 `PpmInitialize` 保留**
   - 针对本板 `IntelSetup`（总长 **`0x17CA`**，`OverClocking Feature = 0x161E`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset = 0x1644`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset = 0x167F`）注入 `A134C001` v5.6 驱动（`DEPEX = VariableWriteArch AND CpuCsrAccess`，含 `SmPerfSnap` / `SmPwrSnap` / `1AF[63]` 与 `OC_LOCK` 加固）与 `FV_BB` 32 位 XIP `A134S3Pei` v5.6；
   - 支持 IA / CLR / SA 三路独立 `[-]` 负压（`5–1000 mV` 防溢出保护，`5 mV` 步进），`MSR 0x610` 与 PCU CSR **`0x0A0040E8 / 0x0A0040EC`** 同步 RMW（禁设 Lock）；**保留原厂未改动 `PpmInitialize (3FFCAE95)`（原位 `0x0C3B80`，15,008 B）**，与同源 `PCHSTRP0 = 0x0020D783` 的 `D4M4 V1.11 / V1.13` 保持一致，避免 8 系桥重启循环或黑屏（零售 `E5-2696 v3` 等 `MSR 0xCE[29] == 0` 的 CPU 长时功耗仍受芯片 145W 熔丝上限约束）。
4. **`FV_MAIN` 零挪动原地 `PAD (0xF0)` 封装 + 隐藏超频 / `0x0081` 内存时序 / `0x03A3` 电流墙解锁 + `$SPF` 偏移同步**
   - 基于 [`bak/X99D3M4_dump.bin`](bak/X99D3M4_dump.bin) 采用 **`FV_MAIN` 零挪动原地 `PAD (0xF0)`** 封装重建：全部未改动原厂模块（含 `PpmInitialize @ 0x0C3B80` 与 `PciBus @ 0x18D5C0`）**0 移位**；同时为已对齐 `800×600` Mode 0 的 `GraphicsConsole (43E7ABDD)` 与 `CsmVideo (29CF55F8)` 重算补齐 PE `CheckSum`；
   - 解锁 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)`、`XE Ratio Limit (0x0381)` 与 `PP0_CURT_CFG_CTRL_MSR (0x03A3)`；
   - 在 `Platform` IFR 插入 15 B `EFI_IFR_REF` 开放原厂不可达的 **`Memory Timings & Voltage Override (0x0081)`**，并已对 `AMITSE $SPF (FE612B72)` 内 **2,187 处** `Platform` IFR 指针精确执行 `+15` 平移校验（单调递增且 100% 命中合法 opcode 边界）。
   - **`SnowMod-D3M4-v5.6` 修复记录（2026-12-31）**：从原厂底包以零挪动 `PAD (0xF0)` 重建 `FV_MAIN`（参考 `X99-CD4-GAMING` 卡 `d6` 修复）、还原原厂未改动 `PpmInitialize`（加入 `ORIG_PPM_BOARDS`）、升级 `A134C001 / A134S3Pei / SnowModBrandDxe` 至 `v5.6`、补齐 `43E7ABDD`/`29CF55F8` PE `CheckSum` 并同步 `board.json` 批次防呆。
5. **精准微码清理（保留 `0x406F1` 与 `MPDT`）**
   - 仅移除末条 `0x000306F2` 微码并同步更新 `FIT`，保留 `0x000306F0/1`、`0x000406F0` 与 **E5 v4 `0x000406F1 rev 0x0B000036`**（2019-03-02）及 `MPDT`。
6. **原厂原生 `PciBus` Resizable BAR 开箱启用（路径 A）**
   - 保留原厂已具备 ExtCap `0x15` 的原生 `PciBus (3C1DE39F)`（绑定 `Setup(0x55)`/`IntelSetup(0x17CA)`），默认启用 `Above 4G` / `Re-Size BAR Support` 并禁用 `CSM`。
7. **四重默认存储全同步**
   - 甜点默认版配置：`OverClocking Feature = Enabled`、`Overclocking Lock = Disabled`、`Above 4G = Enabled`、`Re-Size BAR = Enabled`、`CSM = Disabled`、`OpROM = UEFI`、`Quiet Boot = Enabled`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Ovrd = Enabled` / `PL1/PL2 = Auto (1.2x/1.4x TDP)` / `PL1 Tau = 56s`、`CPU C State = Enabled`、`Package C State limit = C0/C1`、`CPU C3/C6 = Disabled`、`Bi-directional PROCHOT# = Enabled`、`MemTest = Disabled`。
   - 原版默认版（`D3M4ZH_DEF_*`）：恢复原厂核心默认设置（`CSM = Enabled`、`Above 4G / ReBAR = Disabled`、`OverClocking Feature = Disabled`、`0 mV`、`Tau = 1s`；按仓库统一策略保留 `Quiet Boot = Enabled`），完整保留上述全部魔改功能。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

> **`bak/` 文件夹说明**：本目录 [`bak/X99D3M4_dump.bin`](bak/X99D3M4_dump.bin) 即为本次魔改作为基底的原厂 16 MB BIOS 镜像，供前 8 MB IFD/ME 一致性对比与原厂回退使用。

```text
Koenao-X99-D3M4/
├─ D3M4ZH_8M.bin                        # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ D3M4ZH_DEF_8M.bin                    # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ D3M4ZH.ROM                           # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ D3M4ZH_DEF.ROM                       # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # 主板策略、镜像与 SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat     # DOS：16MB 整片刷写脚本
├─ 微码开关工具.bat            # Windows 10/11 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # 本说明文档
└─ bak/
   └─ X99D3M4_dump.bin                  # 原厂 16MB 底包
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`D3M4ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `c2a06b5f84adf994b78060b0b45730bf` | `d3add38b4bd53514515ab7e26850987f15327d8dd6d73a5a9c9b0a1a320a2022` |
| **`D3M4ZH_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `de87730ba002aacfc448667083cb1cb3` | `34b8447f155775c64dbd241ca1d5217f41cf1f953938a8d9501e8ee55969c29f` |
| **`D3M4ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `8a4f59b25e2368c8b75f7abe8add5c8f` | `7f1a32d55ac5758050fa536943b23b723e1dcce632701851ad16d5347a085ca6` |
| **`D3M4ZH_DEF.ROM`** | `16,777,216` | 原版默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `24815c61bf02f4d33f472cc401f7ffb9` | `0d4adefb642ac4a45aa78e36eebc98b685b55457e70f705210a8c7bbbf39bad5` |
| [`bak/X99D3M4_dump.bin`](bak/X99D3M4_dump.bin) | `16,777,216` | 原厂 16MB 底包 | `74ba47493916b43838b174c2ddf3d645` | `86346ab4ebef455070440ef825da928e86d43068c386c799ae9fe3e5e1edceff` |

</details>
