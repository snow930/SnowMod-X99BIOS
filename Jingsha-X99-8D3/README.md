# 劲鲨 JINGSHA X99-8D3 双路（定制版 BIOS）

> **适用主板**：劲鲨 JINGSHA X99-8D3 双路（Dual-Socket LGA2011-3，`$FID = KLX99017`，16 MB SPI Flash）
> **验证状态**：⚠️ 暂未实机测试（已完成全部 FV/FFS 校验和、LZMA 回环、SimSun 16px 零缺字点阵、四重默认存储同步、原厂 IFD/ME 逐字节一致性校验与 `capstone` 反汇编审计，尚待实机上电反馈）
> **快速入口**：[📦 下载整合刷写包（Release Zip）](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-8D3/Jingsha-X99-8D3-flash-kit.zip) · [📄 官方原厂底包备份](bak/X99-8D3.rom)

本定制版 BIOS 基于劲鲨 **X99-8D3 双路**原厂 16 MB 固件 [`bak/X99-8D3.rom`](bak/X99-8D3.rom)（`$FID = KLX99017`，日期 `09/10/2019`）深度打造，为双路 E5 平台提供开箱即用的**中英对照与批注菜单、双路同步全核鸡血、三路独立降压、原生 Resizable BAR 与完整内存时序解锁**，同时完整保留原厂 IFD/ME 与硬件驱动。

---

## ✨ 刷完能带来什么？

- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置 `SimSun 16px` 点阵字库，全固件 0 缺字、显示清晰不乱码。
- **双路 E5 v3 全核鸡血 + 双 CPU 同步降压**：通过 `A134C001` v5 主驱动与 `Js8d3MpAll` 双路伴随驱动，开机自动解锁双颗 CPU 全核最高睿频，并支持在 BIOS 内直接同步调节 Socket 0 与 Socket 1 的 Core / Ring / SA 负压降温（无需反复刷机）。
- **开箱支持原生 Resizable BAR（无需 `ReBarState.exe`）**：已移植同源原生 `PciBus` ReBAR 驱动并与“大于 4G 地址解码”单开关联动，甜点版默认已开启纯 UEFI 与 ReBAR，直接释放现代独显性能。
- **隐藏超频与内存时序全面解锁**：开放原厂隐藏的超频子菜单与 `0x0081` 内存时序/电压调节入口，方便对双路多通道内存进行时序微调。
- **精简微码 & 稳态预设**：精准移除 `0x306F2` 微码并保留 E5 v4 支持与 `MPDT`，默认启用 C2 封装限制与稳态电源参数，降低大幅降压下的轻重负载切换掉压风险。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **核对主板型号与硬件版本**：请务必确认主板为 **劲鲨 JINGSHA X99-8D3 双路主板（Dual-Socket LGA2011-3，16 MB SPI Flash）**。本固件目前 **⚠️ 暂未实机测试**，刷写前请确保供电稳定，建议留存编程器备用或先完成自动备份。
> 2. **按显卡新旧选择 `[1]` 甜点默认版或 `[2]` 原版默认版（`_DEF`）**：运行刷写脚本时需交互选择版本——**现代支持 UEFI GOP 的显卡请选 `[1]` 甜点默认版**（默认关闭 CSM、开启 Above 4G/ReBAR 与各项优化）；**老显卡 / 无 GOP 亮机卡请选 `[2]` 原版默认版（`JS8D3ZH_DEF_8M.bin` / `JS8D3ZH_DEF.ROM`）**，它会恢复默认开启 CSM、关闭 Above 4G/ReBAR 以防黑屏，同时完整保留中英对照与批注界面、双路鸡血、微码精简、原生 ReBAR 与菜单解锁等全部魔改功能。
> 3. **优先使用仅刷 8 MB BIOS 区脚本**：Windows 下强烈推荐优先运行 **`FLASH_WINDOWS_JS8D3_BIOS_ONLY.bat`**，只刷写 8 MB BIOS 区域，完全不动原厂 IFD 与 Intel ME 分区，安全性最高。

---

## 🚀 三步刷写与上手

### 第一步：刷入固件
- **Windows 推荐方式（仅刷 8 MB BIOS 区）**：将解压后的 `Jingsha-X99-8D3` 文件夹放到**纯英文短路径**下（如 `D:\JS8D3\`），右键 **`FLASH_WINDOWS_JS8D3_BIOS_ONLY.bat`** → **以管理员身份运行**。脚本会自动进行硬件预检、将当前 BIOS 区备份为 **`BACKUP_BIOS_PRE_JS8D3.BIN`**，根据你的选择（`[1]` 或 `[2]`）写入镜像并执行 `fc /b` 回读校验（FPT 询问确认时按 **`Y`**）。
- **其他刷写方式**：如需刷写 16 MB 完整镜像，可运行 **`FLASH_WINDOWS_JS8D3_FULL.bat`**（写入 `JS8D3ZH.ROM` / `JS8D3ZH_DEF.ROM`）；DOS 下可将目录复制到 FreeDOS 启动 U 盘后运行 `X_JS8D3.bat` 并按 `Y`。

### 第二步：清 CMOS 并按需调节降压 / 倍频
1. 刷写完成后关机断电清 CMOS，或开机进 BIOS 按 **`F3`** 加载优化默认值，再按 **`F4`** 保存重启。
2. 此时超频总开关、双路同步鸡血、原生 ReBAR、纯 UEFI 与 C2 封装限制均已默认生效，且**默认负压为 `0 mV`**，零风险起步。
3. 如需降压降温或手动限频，可进入 **`Intel 平台设置 → 超频设置`** 参考下表微调（双路两颗 CPU 会自动同步应用）：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 通俗说明 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 双路动态鸡血与调压总开关 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | `0` 自动解锁全核最高睿频；长时满载需降温可手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / `[-]` | 建议从 `-50 mV` 起步烤机测试（`5 mV` 步进） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下适当降 1~2 档可提升缓存与内存控制器稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / `[-]` | 避免缓存降压过深报 WHEA 错（`5 mV` 步进） |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / `[-]` | 运行前会自动探测 `0x80000310`，若零售 CPU 屏蔽该域则自动安全跳过 |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（已默认） | 防止大幅降压后在轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **调整电压偏移时，下方`偏移符号`必须选择 `[-]`（负压降压）！填写 `[+]` 无效。**

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第三步：开启 Windows 11 微码安全旁路
- 进入 Windows 后，右键以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 并按 **`Y`** 启用微软签名微码安全旁路（防止系统更新自动加载 `0x306F2` 微码导致 E5 v3 鸡血失效；再次运行可查看状态或按 `R` 无损还原，**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**）。
- 本版采用原生 `PciBus` Resizable BAR，**无需运行 `ReBarState.exe`**，进系统直接用 GPU-Z 查看 `Resizable BAR` 状态即可。

---

## ❓ 常见问题与回退

- **Q：刷完开机黑屏、进不去系统或老显卡不显示怎么办？**
  - 甜点默认版默认关闭 `CSM` 并开启 `Above 4G Decoding`，部分老显卡或无 UEFI GOP 固件的亮机卡会无法在纯 UEFI 模式下亮屏。
  - 可尝试清 CMOS，或暂借支持 UEFI 的显卡进入 BIOS 打开 `CSM 兼容支持`；也可以直接重刷时选择 **`[2]` 原版默认版（`JS8D3ZH_DEF_8M.bin` / `JS8D3ZH_DEF.ROM`）**。
- **Q：进系统后 GPU-Z 显示 `Resizable BAR: Disabled` 怎么办？**
  - 请确认使用甜点默认版（或已在 BIOS 中确保 **`大于 4G 地址解码 (Above 4G Decoding)` = `启用`** 且 **`CSM 兼容支持` = `禁用`**）。
  - 注意：本板已将原生 ReBAR 直接与 **`大于 4G 地址解码`（`Setup[0x39]`）单开关联动**，无需也无需寻找额外的 `Re-Size BAR` 独立开关或运行 `ReBarState.exe`；同时请确保显卡本身与驱动支持 Resizable BAR，且系统盘为 GPT 分区纯 UEFI 启动。
- **Q：怎么回退到刷机前或官方原厂底包？**
  - **回退到刷机前备份**：以管理员身份打开命令行进入本目录，执行 `fptw64.exe -f BACKUP_BIOS_PRE_JS8D3.BIN -bios` 即可还原 8 MB BIOS 区。
  - **回退到官方原厂底包**：将 [`bak/X99-8D3.rom`](bak/X99-8D3.rom) 复制到同级目录并执行 `fptw64.exe -f X99-8D3.rom`（或使用编程器写入）。
  - **恢复 Windows 原版 Intel 微码**：再次以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 并按 **`R`** 即可无损还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

1. **原厂基底完整保留（IFD / ME / SMBIOS / 硬件驱动）**
   - `JS8D3ZH.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，IFD + Intel ME）与 [`bak/X99-8D3.rom`](bak/X99-8D3.rom)（`$FID = KLX99017`，BIOS 日期 `09/10/2019`）逐字节一致；
   - 完整保留原厂 `DAF4BF89` SMBIOS Type 2 厂商/型号（`X99-D3`），`SnowModBrandDxe` 仅在 `ReadyToBoot` 更新 BIOS Brand/Version（`SnowMod-JS8D3-V2`）与 Type 2 Version（`1.0 / SnowMod-JS8D3-V2`）。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   - 完整汉化 `AMITSE`、`Setup` 与 `Platform` 核心交互菜单，注入 **909 字形**（103 半角 + 806 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中**。
3. **双路全动态鸡血 + Socket 1 伴随驱动 + 双路 PCU CSR 同步（`A134C001` v5 + [`src/Js8d3MpAll.efi`](src/Js8d3MpAll.efi)）**
   - 针对本板 `IntelSetup`（总长 **`0x17CB`**，`OverClocking Feature = 0x161E`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset = 0x1644`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset = 0x167F`）注入 Socket 0 主驱动 `A134C001` 与双路 Socket 1 同步驱动 **`Js8d3MpAll`**（GUID `425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E`，绑定 AMI `MP_SERVICES …3D08`）；
   - AP 回调同步 Socket 1 的 `MSR 0x610`、`0x1AD..0x1AF`、`0x620`、`0x194` 及 `MSR 0x150` 三路 `[-]` 负压（`5–110 mV`，SA 先以 `0x80000310` 探测）；BSP 线程分别对 `SocId = 0` 与 `SocId = 1` 同步写入 PCU CSR **`0x0A0040E8 / 0x0A0040EC`**（禁设 `bit 31` Lock），并由 `PpmInitialize` 三处补丁解除 `ExitPmAuth` 覆写与锁死。
4. **移植同源原生 `PciBus` Resizable BAR（绑定 `大于 4G 地址解码 / Above 4G Decoding` 单开关联动）**
   - 原厂 `PciBus` 不含 ExtCap `0x15` ReBAR 分支，已从同源 `Koenao-X99D4M4` 移植原生 `PciBus (3C1DE39F)` 并重定位 `Setup(0x70)` / `IntelSetup(0x17CB)` / `Above 4G & ReBAR (0x39)`；BIOS 中 `Above 4G Decoding` 默认 `Enabled` 且禁用 `CSM`，开箱自动激活原生 ReBAR（免 `ReBarDxe` 与 `ReBarState.exe`）。
5. **全隐藏超频与 `0x0081` 内存时序解锁 + `$SPF` 偏移同步**
   - 解锁 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)`、`XE Ratio Limit (0x0381)`，插入 15 B `REF` 开放 **`Memory Timings & Voltage Override (0x0081)`**，并已对 `$SPF (FE612B72)` 内 **2,110 处**指针精确 `+15` 平移校验。
   - **`SnowMod-JS8D3-V2` 修复记录**：同步修复 `$SPF + 0x78318` 处 `Platform` FormSet 包长度（`206924 → 206939`，`+15`）、`A134C001` 小端序 `DEPEX`、活跃 NVRAM 尾节点同步及 `FV_MAIN` `17088572` 16 字节对齐。
6. **精准微码清理（保留 `0x406F1` 与 `MPDT`）**
   - 移除 2 份 `0x000306F2` 微码并紧凑前移，保留 `0x000306F0/1`、`0x000406F0` 与 **E5 v4 `0x000406F1 rev 0x0B000021`**（2017-03-01）及 `MPDT`，同步维护 `FIT`。
7. **四重默认存储全同步**
   - 甜点默认版配置：`OverClocking Feature = Enabled`、`OverClocking Lock = Disabled`、`Above 4G = Enabled`、`CSM = Disabled`、`S3 = Disabled`、`CPU C State = Enabled`、`Package C State limit = C2`、`CPU C3/C6 = Disabled`、`Bi-directional PROCHOT# = Enabled`、`MemTest = Disabled`。
   - 原版默认版（`JS8D3ZH_DEF_*`）：四重默认存储全量恢复为原厂默认设置（默认开启 CSM、关闭 Above 4G/ReBAR 等），完整保留上述全部魔改功能。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

> **`bak/` 文件夹说明**：本目录 [`bak/X99-8D3.rom`](bak/X99-8D3.rom) 即为本次魔改作为基底的原厂 16 MB BIOS 镜像，供前 8 MB IFD/ME 一致性对比与原厂回退使用。

```text
Jingsha-X99-8D3/
├─ JS8D3ZH_8M.bin                        # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ JS8D3ZH_DEF_8M.bin                    # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ JS8D3ZH.ROM                           # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ JS8D3ZH_DEF.ROM                       # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_JS8D3_BIOS_ONLY.bat     # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_JS8D3_FULL.bat          # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_JS8D3.bat / X_JS8D3_NOBACKUP.bat    # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat             # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ src/                                  # 双路伴随驱动源码与二进制（A134C001 / Js8d3MpAll）
├─ README.md                             # 本说明文档
└─ bak/
   └─ X99-8D3.rom                        # 原厂 16MB 底包
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`JS8D3ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `1c074c84cd619bcbd5950b98136bfd70` | `bc7e61413b3682690d41a7bc0a045ee34a4008fbfde2abb355f449505cd02591` |
| **`JS8D3ZH_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `d632a6ff6b74b1dfbce11d0f2d3643cf` | `62a55bb19bc40e513fff2905726d4abd3b0322edb9149aa0bce92da47fce348b` |
| **`JS8D3ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `9163d1a19d029e8446780e543adfd76e` | `aa6290aeb037e7d4d1596bba785b9d9d346c9ca76af3249ff232276838760815` |
| **`JS8D3ZH_DEF.ROM`** | `16,777,216` | 原版默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `19edfcdcecb5a6af20c69e8f294aa107` | `0f98de68b288d6a2e5ece683e22b6ec668ad63d8a471b2f5ee7dc5351a7c2463` |
| [`bak/X99-8D3.rom`](bak/X99-8D3.rom) | `16,777,216` | 原厂 16MB 底包 | `dd29d32cffb7727fe6d673cacd638e4b` | `21458135c0be8a4b323fde563d9dfc6cb477dbb05c77fe9447883e2d8a943dee` |
| [`src/A134C001.efi`](src/A134C001.efi) | `11,776` | Socket 0 主驱动（`A134C001` v5 + PCU CSR） | `c510d260c1ddf18a5b66ae6170c26e62` | `b0fa2fa2c2d7c2b28104eace9a31e0e896b78ba667d9bf087ddfc488575ff4b6` |
| [`src/Js8d3MpAll.efi`](src/Js8d3MpAll.efi) | `8,192` | 双路 Socket 1 伴随驱动（AP MSR + BSP CSR） | `4af0ed9eea8cd328e9053787f2bd2d9d` | `c5b061deadfd6dd6d5d6704005f5069bc83320310b32ee42c996ade40f48ce59` |

</details>
