# 科脑 KOENAO X99-D3M4（定制版 BIOS）

> **适用主板**：科脑 KOENAO X99-D3M4（单路 LGA2011-3，`$FID = X99M4005`，16 MB SPI Flash）
> **验证状态**：⚠️ 暂未实机测试（已完成全部 FV/FFS 校验和、LZMA 回环、SimSun 16px 零缺字点阵、四重默认存储同步、原厂 IFD/ME 逐字节一致性校验与 `capstone` 反汇编审计，尚待实机上电反馈）
> **快速入口**：[📦 下载整合刷写包（Release Zip）](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D3M4/X99-D3M4-flash-kit.zip) · [📄 官方原厂底包备份](bak/X99D3M4_dump.bin)

本定制版 BIOS 基于科脑 **X99-D3M4** 原厂 16 MB 固件 [`bak/X99D3M4_dump.bin`](bak/X99D3M4_dump.bin)（`$FID = X99M4005`，BIOS 版本 `5.11` / 日期 `03/06/2024`）深度打造，提供**中英对照与批注菜单、E5 v3 全核鸡血与三路独立降压、原生 Resizable BAR 开箱启用以及完整隐藏内存时序解锁**，同时完整保留原厂 IFD/ME 与硬件驱动。

---

## ✨ 刷完能带来什么？

- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置 `SimSun 16px` 点阵字库，0 缺失字形、清晰不乱码。
- **E5 v3 全核鸡血 + 三路独立降压降温**：注入 `A134C001` v5 驱动，自动解锁全核最高睿频，并可在 BIOS 内直接调节 Core / Ring / SA 负压与倍频限制，告别频繁拆机重刷。
- **原厂原生 Resizable BAR 开箱即用（无需 `ReBarState.exe`）**：保留并直接启用原厂原生 `PciBus` ReBAR 支持，甜点版默认已开启 `Above 4G` 与 `Re-Size BAR Support` 并关闭 `CSM`。
- **隐藏超频与 `0x0081` 内存时序全面解锁**：开放原厂隐藏的超频子菜单与原本不可达的 `Memory Timings & Voltage Override` 菜单，可自由微调内存时序与电压。
- **精准微码清理 & 稳态预设**：仅移除末条 `0x000306F2` 微码并保留 E5 v4 `0x406F1` 支持与 `MPDT`，默认启用 C2 封装限制与防掉压配置。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **核对主板型号与硬件版本**：请务必确认主板为 **科脑 KOENAO X99-D3M4（单路 LGA2011-3，16 MB SPI Flash）**。本固件目前 **⚠️ 暂未实机测试**，刷写前请保证供电稳定，并建议提前留存备份或准备编程器。
> 2. **按显卡新旧选择 `[1]` 甜点默认版或 `[2]` 原版默认版（`_DEF`）**：运行刷写脚本时需交互选择版本——**现代支持 UEFI GOP 的显卡请选 `[1]` 甜点默认版**（默认关闭 CSM、开启 Above 4G / Re-Size BAR 与调优参数）；**老显卡 / 无 GOP 亮机卡请选 `[2]` 原版默认版（`D3M4ZH_DEF_8M.bin` / `D3M4ZH_DEF.ROM`）**，它会恢复默认开启 CSM、关闭 Above 4G/ReBAR 以防黑屏，同时完整保留中英对照与批注界面、鸡血调压、微码精简、原生 ReBAR 与菜单解锁等全部魔改功能。
> 3. **优先使用仅刷 8 MB BIOS 区脚本**：Windows 下强烈推荐优先运行 **`FLASH_WINDOWS_D3M4_BIOS_ONLY.bat`**，只更新 8 MB BIOS 区域，完全不动原厂 IFD 与 Intel ME 分区，安全性最高。

---

## 🚀 三步刷写与上手

### 第一步：刷入固件
- **Windows 推荐方式（仅刷 8 MB BIOS 区）**：将解压后的 `Koenao-X99-D3M4` 目录放到**纯英文短路径**下（如 `D:\D3M4\`），右键 **`FLASH_WINDOWS_D3M4_BIOS_ONLY.bat`** → **以管理员身份运行**。脚本会自动硬件预检、将当前 BIOS 区备份为 **`BACKUP_BIOS_PRE_D3M4.BIN`**，根据你的选择（`[1]` 或 `[2]`）写入镜像并执行 `fc /b` 回读校验（FPT 提示时按 **`Y`**）。
- **其他刷写方式**：如需写入 16 MB 完整镜像，可运行 **`FLASH_WINDOWS_D3M4_FULL.bat`**；DOS 下可复制到 FreeDOS 启动 U 盘后运行 `X_D3M4.bat` 并按 `Y`。

### 第二步：清 CMOS 并按需调节降压 / 倍频
1. 刷写完成后关机断电清 CMOS，或进 BIOS 按 **`F3`** 加载优化默认值并按 **`F4`** 保存重启。
2. 此时超频总开关、原生 ReBAR（`Above 4G` / `Re-Size BAR`）、纯 UEFI 与 C2 封装限制均已默认生效，**默认负压为 `0 mV`** 零风险起步。
3. 如需降压降温或手动限频，进入 **`Intel 平台设置 → 超频设置`** 参考下表微调：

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
- 进入 Windows 后，右键以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 **`Y`** 启用微软签名微码安全旁路（防止系统自动加载 `0x306F2` 微码导致 E5 v3 鸡血失效；再次运行可查看状态或按 `R` 无损还原，**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**）。
- 本版采用原生 `PciBus` Resizable BAR，**无需运行 `ReBarState.exe`**，进系统直接用 GPU-Z 查看 `Resizable BAR` 状态即可。

---

## ❓ 常见问题与回退

- **Q：刷完开机黑屏、进不去系统或老显卡不显示怎么办？**
  - 甜点默认版默认关闭 `CSM` 并开启 `Above 4G` / `Re-Size BAR`，部分老显卡或无 UEFI GOP 固件的亮机卡无法在纯 UEFI 模式下点亮显示。
  - 可清 CMOS 或暂换支持 UEFI 的显卡进 BIOS 开启 `CSM 兼容支持`；也可以重刷时选择 **`[2]` 原版默认版（`D3M4ZH_DEF_8M.bin` / `D3M4ZH_DEF.ROM`）**。
- **Q：进系统后 GPU-Z 显示 `Resizable BAR: Disabled` 怎么办？**
  - 请确认使用的是甜点默认版，并进入 BIOS 检查 `大于 4G 地址解码 (Above 4G Decoding)` 与 `Re-Size BAR Support` 均为 **`启用`**，且 `CSM 兼容支持` 为 **`禁用`**。
  - 同时请确认显卡本体与显卡驱动支持 Resizable BAR，且系统盘为 GPT 分区纯 UEFI 模式启动（无需运行 `ReBarState.exe`）。
- **Q：怎么回退到刷机前或官方原厂底包？**
  - **回退到刷机前备份**：以管理员身份在当前目录执行 `fptw64.exe -f BACKUP_BIOS_PRE_D3M4.BIN -bios` 即可还原 8 MB BIOS 区。
  - **回退到官方原厂底包**：将 [`bak/X99D3M4_dump.bin`](bak/X99D3M4_dump.bin) 复制到同级目录并执行 `fptw64.exe -f X99D3M4_dump.bin`（或用编程器刷回）。
  - **恢复 Windows 原版 Intel 微码**：再次以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 **`R`** 即可无损还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

1. **原厂基底完整保留（IFD / ME / SMBIOS / 硬件驱动）**
   - `D3M4ZH.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，IFD + Intel ME）与 [`bak/X99D3M4_dump.bin`](bak/X99D3M4_dump.bin)（`$FID = X99M4005`，BIOS 版本 `5.11` / 日期 `03/06/2024`）逐字节一致；
   - 完整保留原厂 `DAF4BF89` SMBIOS Type 2 厂商/型号，`SnowModBrandDxe` 仅在 `ReadyToBoot` 更新 BIOS Brand/Version（`SnowMod-D3M4-V2`）与 Type 2 Version。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   - 完整汉化 `AMITSE`、`Setup` 与 `Platform` 核心交互菜单，注入 **888 字形**（103 半角 + 785 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中**。
3. **`A134C001` v5 全动态鸡血 + 三路负压 + PCU CSR RAPL 同步 + `PpmInitialize` 解耦**
   - 针对本板 `IntelSetup`（总长 **`0x17CA`**，`OverClocking Feature = 0x161E`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset = 0x1644`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset = 0x167F`）注入 `A134C001` v5 驱动（`DEPEX = VariableWriteArch AND CpuCsrAccess`）；
   - 支持 IA / CLR / SA 三路独立 `[-]` 负压（`5–110 mV`，`5 mV` 步进），`MSR 0x610` 与 PCU CSR **`0x0A0040E8 / 0x0A0040EC`** 同步 RMW（禁设 Lock）并对 `PpmInitialize (3FFCAE95)` 打 3 处防覆写/防锁死补丁（零售 `E5-2696 v3` 等 `MSR 0xCE[29] == 0` 的 CPU 长时功耗仍受芯片 145W 熔丝上限约束）。
4. **全隐藏超频与 `0x0081` 内存时序解锁 + `$SPF` 偏移同步**
   - 解锁 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)`、`XE Ratio Limit (0x0381)`；
   - 在 `Platform` IFR 插入 15 B `EFI_IFR_REF` 开放原厂不可达的 **`Memory Timings & Voltage Override (0x0081)`**，并已对 `AMITSE $SPF (FE612B72)` 内 **2,187 处** `Platform` IFR 指针精确执行 `+15` 平移校验（单调递增且 100% 命中合法 opcode 边界）。
   - **`SnowMod-D3M4-V2` 修复记录**：同步修复 `$SPF + 0x761C4` 处 `Platform` FormSet 包长度（`206978 → 206993`，`+15`）、`A134C001` 小端序 `DEPEX`、清理无效 PAD GUID 及活跃 NVRAM 尾节点全同步。
5. **精准微码清理（保留 `0x406F1` 与 `MPDT`）**
   - 仅移除末条 `0x000306F2` 微码并同步更新 `FIT`，保留 `0x000306F0/1`、`0x000406F0` 与 **E5 v4 `0x000406F1 rev 0x0B000036`**（2019-03-02）及 `MPDT`。
6. **原厂原生 `PciBus` Resizable BAR 开箱启用（路径 A）**
   - 保留原厂已具备 ExtCap `0x15` 的原生 `PciBus (3C1DE39F)`（绑定 `Setup(0x55)`/`IntelSetup(0x17CA)`），默认启用 `Above 4G` / `Re-Size BAR Support` 并禁用 `CSM`。
7. **四重默认存储全同步**
   - 甜点默认版配置：`OverClocking Feature = Enabled`、`Overclocking Lock = Disabled`、`Above 4G = Enabled`、`Re-Size BAR = Enabled`、`CSM = Disabled`、`S3 = Disabled`、`CPU C State = Enabled`、`Package C State limit = C2`、`CPU C3/C6 = Disabled`、`Bi-directional PROCHOT# = Enabled`、`MemTest = Disabled`。
   - 原版默认版（`D3M4ZH_DEF_*`）：四重默认存储全量恢复为原厂默认设置（默认开启 CSM、关闭 Above 4G/ReBAR 等），完整保留上述全部魔改功能。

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
├─ FLASH_WINDOWS_D3M4_BIOS_ONLY.bat     # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_D3M4_FULL.bat          # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_D3M4.bat / X_D3M4_NOBACKUP.bat     # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat            # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # 本说明文档
└─ bak/
   └─ X99D3M4_dump.bin                  # 原厂 16MB 底包
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`D3M4ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `1aa0bc483599c8b83ca25b6ad4b456f3` | `fc22bee02e6a776bfe7089102db46a9699ed1c908732cc41f36cf00f6cbb8201` |
| **`D3M4ZH_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `be10dafaa0368ede39ef6527b42e7ea4` | `265b6fdcdb12c428aee965a6b12c4209ac86022fbeb256e0f6276e92d61b8906` |
| **`D3M4ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `59f420ac3a0abff52d8b03a6ef59a3d5` | `cb0417b14cb3c870e34aed4af037773fd5d6fe0882a153d28cc54bbb03171e9c` |
| **`D3M4ZH_DEF.ROM`** | `16,777,216` | 原版默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `e78735cda1dcb0325475ac5f5eec9e58` | `350a129c920f094a364d9298f5d5b87248259b54c1a0e5d9b92474e5b33f073e` |
| [`bak/X99D3M4_dump.bin`](bak/X99D3M4_dump.bin) | `16,777,216` | 原厂 16MB 底包 | `74ba47493916b43838b174c2ddf3d645` | `86346ab4ebef455070440ef825da928e86d43068c386c799ae9fe3e5e1edceff` |

</details>
