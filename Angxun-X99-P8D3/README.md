# 昂迅 X99-P8D3 V2.2（定制版 BIOS）

> **适用主板**：昂迅 X99-P8D3 V2.2（单路 LGA2011-3，16 MB SPI Flash） ｜ **验证状态**：⚠️ 暂未实机测试
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P8D3/X99-P8D3-flash-kit.zip)

基于昂迅 **X99-P8D3 V2.2** 原厂 16 MB 固件 [`bak/XP8D3005.bin`](bak/XP8D3005.bin)（`12/30/2025`）深度定制，完整保留原厂 IFD/ME、Type 2 主板标识与硬件驱动，提供中英对照与批注菜单、E5 v3 全动态鸡血、三路独立负压、PCU CSR RAPL 同步及原生 ReBAR。

---

## ✨ 刷完能带来什么？

- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；嵌入 `919` 字形 `SimSun 16px` 点阵字库，经校验 0 缺字、0 空白点阵、0 术语黑名单命中。
- **E5 v3 全核鸡血 + IA/CLR/SA 三路负压 + 功耗墙解耦**：内置 `A134C001` v5 全动态引擎，支持核心（IA）、环形总线（CLR）与系统代理（SA）三路 `5–110 mV` 独立负压，并同步 PCU CSR 与 `PpmInitialize` 解耦（默认兜底 `205W/230W`，上限 `300W/350W`）；插 E5 v4 自动保留调压并跳过倍频解锁。
- **原厂原生 Resizable BAR**：原厂 `PciBus` 已原生支持 ReBAR 并完成重定位适配，默认启用 `Above 4G` 与 `Re-Size BAR Support` 并关闭 `CSM`，无需运行 `ReBarState.exe` 与 `ReBarDxe`。
- **开箱即用稳定性调优**：默认开启超频总开关、默认负压 `0 mV` 零风险起步，封装 C 状态默认设为 `C2` 并关闭 `C3/C6` 防止低负载掉压冻屏，同时解锁隐藏超频菜单（原厂已开放内存时序）；另附原版默认版镜像兼容无 GOP 老显卡。
- **Win11 24H2/25H2 微码安全旁路**：配套 `WIN11_MCUPDATE_TOGGLE.bat`，采用微软原厂 WHQL 签名文件占位替代，避免直接删文件引发的开机修复循环。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **核对主板型号与测试状态**：请务必确认主板为 **昂迅 ANGXUN X99-P8D3 V2.2（单路 LGA2011-3，16 MB SPI Flash）** 后再刷写。本版本已完成全部容器校验、点阵校验与反汇编审计，但**暂未在真实主板上实机测试**，请务必先做好备份再动手。
> 2. **刷机时按显卡选择 `[1]` 或 `[2]`**：运行刷写脚本时会提示二选一——主流支持 UEFI GOP 的显卡 + GPT 系统盘请选 **`[1]` 甜点默认版**（`P8D3ZH_8M.bin`，默认关 CSM、直接开原生 ReBAR）；若使用老显卡、矿卡、无 GOP 显卡或不确定兼容性，请先选 **`[2]` 原版默认版**（`P8D3ZH_DEF_8M.bin`，保留全部魔改功能但保持原厂默认开启 CSM，确保先安全点亮画面）。
> 3. **优先仅刷 8 MB BIOS 区**：推荐优先运行 **`FLASH_WINDOWS_P8D3_BIOS_ONLY.bat`**（自动硬件预检、备份原片至 `BACKUP_BIOS_PRE_P8D3.BIN`、写入后执行 `fc /b` 回读校验），不动原厂 IFD/ME 与网卡 MAC，风险更低。

---

## 🚀 三步刷写与上手

### 第 1 步：一键刷入（Windows）

1. 将解压后的 `Angxun-X99-P8D3` 文件夹放到**纯英文短路径**下（例如 `D:\P8D3\`）。
2. 右键 **`FLASH_WINDOWS_P8D3_BIOS_ONLY.bat`** → **以管理员身份运行**（脚本会自动备份 `BACKUP_BIOS_PRE_P8D3.BIN`）。
3. 按提示输入 **`1`**（甜点默认版 `P8D3ZH_8M.bin`）或 **`2`**（原版默认版 `P8D3ZH_DEF_8M.bin`），FPT 提示确认时按 **`Y`**，等待刷写与 `fc /b` 回读校验完成即可。

> **备用方式**：如需写入完整 16 MB 镜像，可运行 **`FLASH_WINDOWS_P8D3_FULL.bat`** 刷入 `P8D3ZH.ROM`；DOS 下可将文件复制到 FreeDOS U 盘根目录后运行 **`X_P8D3.bat`** 并按 `Y`。

### 第 2 步：清 CMOS & 按需调降压

1. 刷写完成后重启并清一次 CMOS，或进 BIOS 按 **`F3`** 加载优化默认值并按 **`F4`** 保存重启。
2. 此时超频总开关、原生 Resizable BAR（`Above 4G`）、纯 UEFI、`C2` 封装限制均已默认生效，默认负压 `0 mV` 零风险起步。
3. 按需进入 **`Intel 平台设置 → 超频设置`** 调整降压与倍频：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 说明 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | `0` 自动解锁全核最高睿频；长时满载降温可按需手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / **`[-]`** | 建议从 `-50 mV` 起步烤机（有效范围 `5–110 mV`，`5 mV` 步进） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / **`[-]`** | 避免缓存降压过深报 WHEA（有效范围 `5–110 mV`，`5 mV` 步进） |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / **`[-]`** | 运行前先探测 `0x80000310`，零售步进屏蔽 Domain 3 时自动安全跳过 |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> 调节电压时，**`偏移符号` 必须选 `[-]`**！填 `[+]` 无效（驱动只处理负压，正压会被直接忽略）。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第 3 步：开启 Win11 微码开关（仅 E5 v3 鸡血需要）

> 若你使用的是 **E5 v4 处理器**，无需运行微码旁路脚本，可跳过此步直接进系统验证。

1. 进入 Windows 后，右键以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`**，按 **`Y`** 启用微软签名微码旁路（**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**）。
2. 重启电脑，打开 **HWiNFO / CPU-Z / GPU-Z** 确认全核睿频、三路负压与 Resizable BAR 均已生效（无需运行 `ReBarState.exe`）。

---

## ❓ 常见问题与回退

- **Q：刷完后黑屏、进不去系统或一直进 BIOS 怎么办？**
  - 请先关机断电清一次 CMOS。
  - 若使用老显卡 / 矿卡 / 无 GOP 显卡导致关 CSM 后黑屏，请重刷并选择 **`[2]` 原版默认版**（`P8D3ZH_DEF_8M.bin`），它默认保持 CSM 开启以便安全亮机。
  - 若进不了 Windows 而是回到 BIOS，通常是因为原系统盘为 **MBR 分区**而甜点版默认关闭了 CSM：可在 BIOS 中临时重新开启 CSM，或将系统盘无损转为 GPT 分区。
- **Q：进系统后 GPU-Z 里 Resizable BAR 仍然显示 `Disabled` 怎么办？**
  - 请确认显卡与驱动支持 ReBAR（如 RTX 30/40、RX 6000/7000、Intel Arc 等），且系统为纯 UEFI 引导（`CSM` 已关闭、系统盘为 GPT 分区）。
  - 检查 BIOS 中 `大于 4G 地址解码` 与 `Resizable BAR 支持` 均为 `启用`；本版为原生 ReBAR，无需且不要再运行 `ReBarState.exe`。
- **Q：怎么回退到刷机前或官方原厂底包？**
  - **回退到刷机前备份（推荐）**：以管理员身份打开命令行进入套件目录，使用自动生成的备份文件执行 `fptw64.exe -f BACKUP_BIOS_PRE_P8D3.BIN -bios`。
  - **回退到官方原厂底包**：将 [`bak/XP8D3005.bin`](bak/XP8D3005.bin) 复制到套件根目录并执行 `fptw64.exe -f XP8D3005.bin`。
  - **还原 Win11 原版 Intel 微码**：再次运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 **`R`** 即可一键无损恢复。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于昂迅 **X99-P8D3 V2.2** 原厂 16 MB 固件 [`bak/XP8D3005.bin`](bak/XP8D3005.bin)（`$FID = XP8D3005`，BIOS 版本 `5.11` / 日期 `12/30/2025`，SMBIOS Type 2 保留原厂 `INTEL / X99-P8D3`）深度定制，已完成全部 FV/FFS 校验和、LZMA 回环、SimSun 16px 零缺字点阵、四重默认存储同步、原厂 IFD/ME 逐字节一致性校验与 `capstone` 反汇编审计。

1. **原厂基底完整保留（IFD / ME / SMBIOS / 硬件驱动）**：
   - `P8D3ZH.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，IFD + Intel ME）与 [`bak/XP8D3005.bin`](bak/XP8D3005.bin) 逐字节一致；
   - 完整保留原厂 `DAF4BF89` SMBIOS Type 2 厂商/型号（`INTEL / X99-P8D3`），`SnowModBrandDxe` 仅在 `ReadyToBoot` 更新 BIOS Brand/Version（`SnowMod-XP8D3-005`）与 Type 2 Version。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**：
   - 完整汉化 `AMITSE`、`Setup` 与 `Platform` 核心交互菜单，注入 **919 字形**（103 半角 + 816 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中**。
3. **`A134C001` v5 全动态鸡血 + 三路负压 + PCU CSR RAPL 同步 + `PpmInitialize` 解耦**：
   - 针对本板 `IntelSetup`（总长 **`0x17CB`**，`OverClocking Feature = 0x161E`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset = 0x1644`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset = 0x167F`）注入 `A134C001` v5 驱动（`DEPEX = VariableWriteArch AND CpuCsrAccess`）；
   - 支持 IA（`0x80000011`）、CLR（`0x80000211`）、SA（`0x80000310` 探测后写入 `0x80000311`）三路独立 `[-]` 负压（`5–110 mV`，`5 mV` 步进，禁 `+` 正压，带 `RUN_BUSY` 轮询与 `DL == 0` 校验）；
   - `MSR 0x610` 采用 `IFR 用户优先 + 205W/230W 兜底 + 300W/350W 钳位`（禁设 `bit 63` Lock），并同步 RMW 写入 Uncore PCU CSR **`0x0A0040E8 / 0x0A0040EC`**（禁设 `bit 31` Lock），同时对 `PpmInitialize (3FFCAE95)` 实施 3 处字节补丁解除 `MSR 0xCE[29]` 覆写与 `ExitPmAuth` 阶段 `0x0A0040EC[31]` 无条件锁死（注：零售 `E5-2696 v3` 等 `MSR 0xCE[29] == 0` 的 CPU 长时功耗仍受芯片内部 145W 熔丝上限约束）。
4. **隐藏超频菜单解锁（原厂已开放内存时序）**：
   - 解除 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)` 与 `XE Ratio Limit (0x0381)` 的隐藏限制；本板原厂已直接开放 `Memory Timings & Voltage Override (0x0081)`，保持原生可达（`$SPF` 仅同步 16 项默认值，无需指针平移）。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插，保留 `MPDT`）**：
   - 从 `17088572` 微码区移除 `0x000306F2`，保留 `0x000306F1`、`0x000406F0` 与 **Broadwell-EP E5 v4 `0x000406F1 rev 0x0B000038`**（2019-06-18），同步维护 `FIT` 与 `MPDT`。
6. **原厂原生 `PciBus` Resizable BAR 开箱启用（路径 A）**：
   - 原厂 `PciBus (3C1DE39F)` 已原生支持 PCIe ExtCap `0x15` 并重定位至本板 `Setup (0x7E)` / `IntelSetup (0x17CB)`，无需移植或 `ReBarDxe`；已四重默认开启 `Above 4G` / `Re-Size BAR Support` 并禁用 `CSM`。
7. **四重默认存储全同步**：
   - 默认配置：`OverClocking Feature = Enabled`、`Overclocking Lock = Disabled`、`Above 4G = Enabled`、`Re-Size BAR = Enabled`、`CSM = Disabled`、`S3 = Disabled`、`CPU C State = Enabled`、`Package C State limit = C2`、`CPU C3/C6 = Disabled`、`Bi-directional PROCHOT# = Enabled`、`MemTest = Disabled`。
8. **原版默认版（`P8D3ZH_DEF_8M.bin` / `P8D3ZH_DEF.ROM`）**：
   - 完整保留全部魔改功能（中英对照与批注界面 + SimSun 16px 字库、`A134C001`/三路调压、微码精简、原生 ReBAR、隐藏菜单解锁与品牌印记），同时将四重默认存储**全量恢复为原厂默认设置**（默认开启 CSM、关闭 Above 4G/ReBAR 等），专为**关闭 CSM 后无法显示的老显卡 / 无 GOP 显卡**提供开箱兼容。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

> **`bak/` 文件夹说明**：本目录 [`bak/XP8D3005.bin`](bak/XP8D3005.bin) 即为本次魔改作为基底的原厂 16 MB BIOS 镜像，供前 8 MB IFD/ME 一致性对比与原厂回退使用。

```text
Angxun-X99-P8D3/
├─ P8D3ZH_8M.bin                        # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ P8D3ZH_DEF_8M.bin                    # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ P8D3ZH.ROM                           # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ P8D3ZH_DEF.ROM                       # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_P8D3_BIOS_ONLY.bat     # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_P8D3_FULL.bat          # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_P8D3.bat / X_P8D3_NOBACKUP.bat     # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat            # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # 本说明文档
└─ bak/
   └─ XP8D3005.bin                      # 原厂 16MB 底包
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`P8D3ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `c7758c052f3a070ca7c8a42cde3c19e1` | `65d573a99c06884771dcfd928367d840db1ae22c95cea478430534ace472da44` |
| **`P8D3ZH_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `794107916a63fa6bf6ed09766c163f56` | `d2571b909ea16bfe3602a6e2bd79666b66463eeeea08482470e25dcac6cc9f77` |
| **`P8D3ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `9cff989827347218a4436b1ab1f82cf4` | `c9eeb1e2510b09aec6aa7d46e5258d042aae4d76bc8f428cfd0da50cb69c23cb` |
| **`P8D3ZH_DEF.ROM`** | `16,777,216` | 原版默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `498dee738bad6a123509b43c4e561859` | `2d6e6158a773652ac2fd07f76b9c866f929739250fdc758534f172da217faf57` |
| [`bak/XP8D3005.bin`](bak/XP8D3005.bin) | `16,777,216` | 原厂 16MB 底包 | `f666507631f119714137c350bc4424aa` | `7c9a455b1d6bfa08dc1916165cc41c512c2bf8dc9ad144f584f3bdf751fe978f` |

</details>
