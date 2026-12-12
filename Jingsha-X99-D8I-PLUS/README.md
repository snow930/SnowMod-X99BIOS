# 劲鲨 JINGSHA X99-D8I+（定制版 BIOS）

> **适用主板**：劲鲨 JINGSHA X99-D8I+（单路 LGA2011-3，`$FID = X99-D007`，16 MB SPI Flash，严格不含双路伴随驱动）
> **验证状态**：⚠️ 暂未实机测试（已完成全部 FV/FFS 校验和、LZMA 回环、SimSun 16px 零缺字点阵、四重默认存储同步、原厂 IFD/ME 逐字节一致性校验与 `capstone` 反汇编审计，尚待实机上电反馈）
> **快速入口**：[📦 下载整合刷写包（Release Zip）](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D8I-PLUS/X99-D8I-PLUS-flash-kit.zip) · [📄 官方原厂底包备份](bak/Jingsha_X99-D8I-PLUS_orig.rom)

本定制版 BIOS 基于劲鲨 **X99-D8I+** 原厂 16 MB 固件 [`bak/Jingsha_X99-D8I-PLUS_orig.rom`](bak/Jingsha_X99-D8I-PLUS_orig.rom)（`$FID = X99-D007`，`Ver: X99-D8I 007` / 日期 `10/17/2020`）深度定制，带来**中英对照与批注菜单、E5 v3 全核鸡血与三路独立降压、原生 Resizable BAR 开箱启用与隐藏内存时序解锁**，并完整保留原厂 IFD/ME 与硬件驱动。

---

## ✨ 刷完能带来什么？

- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置 `SimSun 16px` 点阵字库，全固件 0 缺字、不缺字不乱码。
- **E5 v3 全核鸡血 + 三路独立降压降温**：注入 `A134C001` v5 驱动，开机自动解锁全核最高睿频，支持在 BIOS 内直接调节 Core / Ring / SA 负压偏移与限频（无需反复重刷 BIOS）。
- **开箱支持原生 Resizable BAR（无需 `ReBarState.exe`）**：已移植同源原生 `PciBus` ReBAR 驱动并与“大于 4G 地址解码”单开关联动，甜点版默认开启纯 UEFI 与 ReBAR，直接发挥现代独显性能。
- **隐藏超频与 `0x0081` 内存时序全面解锁**：开放原厂隐藏的超频菜单以及 `Memory Timings & Voltage Override` 入口，可在 BIOS 中直接微调内存时序与电压。
- **精准微码清理 & 稳态预设**：清理 `0x306F2` 微码并保留 E5 v4 `0x406F1` 支持与 `MPDT`，默认启用 C2 封装限制与稳态电源设置，兼顾高温降压稳定性。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **核对主板型号与硬件版本**：请务必确认主板为 **劲鲨 JINGSHA X99-D8I+（单路 LGA2011-3，16 MB SPI Flash，严格不含双路伴随驱动）**。本固件目前 **⚠️ 暂未实机测试**，刷写前请保证供电稳定，并做好备份或自备编程器以防万一。
> 2. **按显卡新旧选择 `[1]` 甜点默认版或 `[2]` 原版默认版（`_DEF`）**：运行刷写脚本时需交互选择版本——**现代支持 UEFI GOP 的显卡请选 `[1]` 甜点默认版**（默认关闭 CSM、开启 Above 4G/ReBAR 与调优预设）；**老显卡 / 无 GOP 亮机卡请选 `[2]` 原版默认版（`D8IZH_DEF_8M.bin` / `D8IZH_DEF.ROM`）**，它会恢复默认开启 CSM、关闭 Above 4G/ReBAR 以防黑屏，同时完整保留中英对照与批注界面、鸡血调压、微码精简、原生 ReBAR 与菜单解锁等全部魔改功能。
> 3. **优先使用仅刷 8 MB BIOS 区脚本**：Windows 下强烈推荐优先运行 **`FLASH_WINDOWS_D8I_BIOS_ONLY.bat`**，只刷写 8 MB BIOS 区域，完全不动原厂 IFD 与 Intel ME 分区，安全性最高。

---

## 🚀 三步刷写与上手

### 第一步：刷入固件
- **Windows 推荐方式（仅刷 8 MB BIOS 区）**：将解压后的 `Jingsha-X99-D8I-PLUS` 目录放到**纯英文短路径**下（如 `D:\D8I\`），右键 **`FLASH_WINDOWS_D8I_BIOS_ONLY.bat`** → **以管理员身份运行**。脚本会自动硬件预检、将当前 BIOS 区备份为 **`BACKUP_BIOS_PRE_D8I.BIN`**，根据你的选择（`[1]` 或 `[2]`）写入镜像并执行 `fc /b` 回读校验（FPT 提示时按 **`Y`**）。
- **其他刷写方式**：如需写入 16 MB 完整镜像，可运行 **`FLASH_WINDOWS_D8I_FULL.bat`**；DOS 下可复制到 FreeDOS 启动 U 盘后运行 `X_D8I.bat` 并按 `Y`。

### 第二步：清 CMOS 并按需调节降压 / 倍频
1. 刷写完成后关机断电清 CMOS，或进 BIOS 按 **`F3`** 加载优化默认值并按 **`F4`** 保存重启。
2. 此时超频总开关、原生 ReBAR（`Above 4G`）、纯 UEFI 与 C2 封装限制均已默认生效，**默认负压为 `0 mV`** 零风险起步。
3. 如需降压降温或手动锁频，进入 **`Intel 平台设置 → 超频设置`** 参考下表微调：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 通俗说明 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | `0` 自动解锁全核最高睿频；长时满载降温可按需手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / `[-]` | 建议从 `-50 mV` 起步烤机测试（`5 mV` 步进） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / `[-]` | 避免缓存降压过深报 WHEA（`5 mV` 步进） |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / `[-]` | 运行前先探测 `0x80000310`，零售步进屏蔽 Domain 3 时自动安全跳过 |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **调整电压偏移时，下方`偏移符号`必须选择 `[-]`（负压降压）！填写 `[+]` 无效。**

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第三步：开启 Windows 11 微码安全旁路
- 进入 Windows 后，右键以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 **`Y`** 启用微软签名微码安全旁路（防止系统自带微码导致 E5 v3 鸡血失效；再次运行可查看状态或按 `R` 无损还原，**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**）。
- 本版采用原生 `PciBus` Resizable BAR，**无需运行 `ReBarState.exe`**，进系统直接用 GPU-Z 查看 `Resizable BAR` 状态即可。

---

## ❓ 常见问题与回退

- **Q：刷完开机黑屏、进不去系统或老显卡不显示怎么办？**
  - 甜点默认版默认关闭 `CSM` 并开启 `Above 4G Decoding`，部分老显卡或无 UEFI GOP 的亮机卡无法在纯 UEFI 模式下显示画面。
  - 可先清 CMOS 或暂换支持 UEFI 的显卡进 BIOS 开启 `CSM 兼容支持`；也可以重刷时选择 **`[2]` 原版默认版（`D8IZH_DEF_8M.bin` / `D8IZH_DEF.ROM`）**。
- **Q：进系统后 GPU-Z 显示 `Resizable BAR: Disabled` 怎么办？**
  - 请确认使用的是甜点默认版（或已在 BIOS 中确保 **`大于 4G 地址解码 (Above 4G Decoding)` = `启用`** 且 **`CSM 兼容支持` = `禁用`**）。
  - 注意：本板已将原生 ReBAR 直接与 **`大于 4G 地址解码`（`Setup+0x1D`）单开关联动**，BIOS 菜单中没有单独的 `Re-Size BAR` 选项属于正常现象，无需再找其他开关，也无需运行 `ReBarState.exe`；同时需确保显卡/驱动支持且系统为 GPT 纯 UEFI 引导。
- **Q：怎么回退到刷机前或官方原厂底包？**
  - **回退到刷机前备份**：以管理员身份在当前目录执行 `fptw64.exe -f BACKUP_BIOS_PRE_D8I.BIN -bios` 即可还原 8 MB BIOS 区。
  - **回退到官方原厂底包**：将 [`bak/Jingsha_X99-D8I-PLUS_orig.rom`](bak/Jingsha_X99-D8I-PLUS_orig.rom) 复制到同级目录并执行 `fptw64.exe -f Jingsha_X99-D8I-PLUS_orig.rom`（或用编程器刷回）。
  - **恢复 Windows 原版 Intel 微码**：再次以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 **`R`** 即可无损还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

1. **原厂基底完整保留（IFD / ME / SMBIOS / 硬件驱动）**
   - `D8IZH.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，IFD + Intel ME）与 [`bak/Jingsha_X99-D8I-PLUS_orig.rom`](bak/Jingsha_X99-D8I-PLUS_orig.rom)（原文件 `劲鲨 X99-d8i+2020原bios.rom`，`$FID = X99-D007`，平台串 `Ver: X99-D8I 007` / 日期 `10/17/2020`）逐字节一致；
   - 完整保留原厂 `DAF4BF89` SMBIOS Type 2 厂商/型号（`JINGSHA / X99-D8I`），`SnowModBrandDxe` 仅在 `ReadyToBoot` 更新 BIOS Brand/Version（`SnowMod-JSD8I-V2`）与 Type 2 Version。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   - 完整汉化 `AMITSE`、`Setup` 与 `Platform` 核心交互菜单，注入 **906 字形**（103 半角 + 803 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中**。
3. **`A134C001` v5 全动态鸡血 + 三路负压 + PCU CSR RAPL 同步 + `PpmInitialize` 解耦**
   - 针对本板 `IntelSetup`（总长 **`0x17A4`**，`OverClocking Feature = 0x15F8`、`Core Max OC Ratio = 0x161A`、`Core Voltage Offset = 0x161E`、`CLR Max OC Ratio = 0x1655`、`CLR Voltage Offset = 0x1659`）注入单路 `A134C001` v5 驱动（`DEPEX = VariableWriteArch AND CpuCsrAccess`）；
   - 支持 IA / CLR / SA 三路独立 `[-]` 负压（`5–110 mV`，`5 mV` 步进），`MSR 0x610` 与 PCU CSR **`0x0A0040E8 / 0x0A0040EC`** 同步 RMW（禁设 Lock）并对 `PpmInitialize (3FFCAE95)` 打 3 处防覆写/防锁死补丁（零售 `E5-2696 v3` 等 `MSR 0xCE[29] == 0` 的 CPU 长时功耗仍受芯片 145W 熔丝上限约束）。
4. **移植同源原生 `PciBus` Resizable BAR（绑定 `大于 4G 地址解码 / Above 4G Decoding` 单开关联动）**
   - 原厂 `PciBus` 不含 ExtCap `0x15` ReBAR 分支，已从同源 `Koenao-X99D4M4` 移植原生 `PciBus (3C1DE39F)` 并指令级重定位至本板 `Setup(0x55)` / `IntelSetup(0x17A4)` / `Above 4G (0x1D)`；默认开启 `Above 4G Decoding` 并禁用 `CSM`，开箱自动启用原生 ReBAR（免 `ReBarDxe` 与 `ReBarState.exe`）。
5. **全隐藏超频与 `0x0081` 内存时序解锁 + `$SPF` 偏移同步**
   - 解锁 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)`、`XE Ratio Limit (0x0381)`，插入 15 B `REF` 开放 **`Memory Timings & Voltage Override (0x0081)`**，并已对 `$SPF (FE612B72)` 内 **2,028 处**指针精确 `+15` 平移校验。
   - **`SnowMod-JSD8I-V2` 修复记录**：同步修复 `$SPF + 0x755F0` 处 `Platform` FormSet 包长度（`204720 → 204735`，`+15`）、`A134C001` 小端序 `DEPEX`、清理无效 PAD GUID 并完成 `FV_MAIN` `17088572` 16 字节对齐。
6. **精准微码清理（保留 `0x406F1` 与 `MPDT`）**
   - 移除 2 份 `0x000306F2` 微码并紧凑前移，保留 `0x000306F0/1`、`0x000406F0` 与 **E5 v4 `0x000406F1 rev 0x0B000021`**（2017-03-01）及 `MPDT`，同步维护 `FIT`。
7. **四重默认存储全同步**
   - 甜点默认版配置：`OverClocking Feature = Enabled`、`Overclocking Lock = Disabled`、`Above 4G = Enabled`、`CSM = Disabled`、`S3 = Disabled`、`CPU C State = Enabled`、`Package C State limit = C2`、`CPU C3/C6 = Disabled`、`Bi-directional PROCHOT# = Enabled`、`MemTest = Disabled`。
   - 原版默认版（`D8IZH_DEF_*`）：四重默认存储全量恢复为原厂默认设置（默认开启 CSM、关闭 Above 4G/ReBAR 等），完整保留上述全部魔改功能。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

> **`bak/` 文件夹说明**：本目录 [`bak/Jingsha_X99-D8I-PLUS_orig.rom`](bak/Jingsha_X99-D8I-PLUS_orig.rom) 即为本次魔改作为基底的原厂 16 MB BIOS 镜像，供前 8 MB IFD/ME 一致性对比与原厂回退使用。

```text
Jingsha-X99-D8I-PLUS/
├─ D8IZH_8M.bin                          # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ D8IZH_DEF_8M.bin                      # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ D8IZH.ROM                             # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ D8IZH_DEF.ROM                         # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_D8I_BIOS_ONLY.bat       # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_D8I_FULL.bat            # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_D8I.bat / X_D8I_NOBACKUP.bat        # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat             # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                             # 本说明文档
└─ bak/
   └─ Jingsha_X99-D8I-PLUS_orig.rom      # 原厂 16MB 底包
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`D8IZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `c251d1ef9d25a0400b2380e6d375b92f` | `4db1d96b077c223a0da3a25842d70d5123d1eb3838d2f4c3ce2cde9f5a889e99` |
| **`D8IZH_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `70fe2f3f53df1f101c24b8c9a5dc15f4` | `05b97e6ec13c5b6507251f896bb9975dbba51bfcc01927f2893f00b67367b57c` |
| **`D8IZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `fc12caf2574d5aea35b55aa098f660e8` | `85a00b4ae286c35ffd0f4c709b97ecf76abed7e794a5770af6303255e704fbf4` |
| **`D8IZH_DEF.ROM`** | `16,777,216` | 原版默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `c7c7ed6b6b0f89cdbc89c408f977097a` | `6c84b9881389d3434475b8a36050bdbbb5023205305e807c26975d0ca0369113` |
| [`bak/Jingsha_X99-D8I-PLUS_orig.rom`](bak/Jingsha_X99-D8I-PLUS_orig.rom) | `16,777,216` | 原厂 16MB 底包 | `8fbd40849bc15feeccd3418a71c4ccd9` | `a2cefde0e7007df9dd4f9400b68fcb1d023e629aa3af6221e00c1ecf27fb4fa2` |

</details>
