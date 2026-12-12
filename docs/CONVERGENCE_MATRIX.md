# SnowMod-X99BIOS 固件架构收敛与稳定性审计基线

> 本文件由 `python tools/audit_convergence.py --markdown docs/CONVERGENCE_MATRIX.md` 自动扫描全部 45 款主板二进制镜像生成。

## 一、核心收敛指标汇总

- **覆盖主板**：45 款（已验证 9 款 / 未实机测试 36 款）
- **容器 / FIT / 微码 / `_DEF` 一致性**：异常镜像 **0** 款（45 款全部通过 `IFD/ME`、`8M==ROM[8M:]`、`FIT`、`0x306F2` 清除、`MPDT` 与 LZMA 校验）
- **`A134C001` 主线**：`v5` 主镜像 **45** 款 / 经典主镜像 **0** 款；存在 `MSR 0x620`（`MIN/MAX` 字节序互换）缺陷的主镜像：**0** 款
- **`PpmInitialize (3FFCAE95)` 策略收敛**：已打 3 点补丁 **43** 款（PE CheckSum 未更新：**0** 款）；保留原厂 `PpmInitialize` 的 `v5.1` 主镜像：**2** 款（`Huananzhi-X99-QD4`、`Koenao-X99D4M4`）
- **活跃 NVRAM 未同步风险**：检出 **0** 款主板存在活跃 `FV0/FV1` 或活跃 `Setup`/`IntelSetup` 尾节点与 `StdDefaults` 不一致

## 二、全 45 款主板逐项审计矩阵

| 主板目录 | 状态 | 主镜像 | `A134C001` | 诊断变量 | `620`缺陷 | `PpmInitialize` | `CheckSum` | 活跃 NVRAM 问题 | `_DEF`一致性 | 可选 `_V5` |
|---|---|---|---|---|---|---|---|---|---|---|
| `Aigo-X99-D3MAX` | 未测 | `D3MAXZH_8M.bin` | `v5-C(11776B)` | `Dd41A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Angxun-X99-2D3-V1.02` | 未测 | `2D3ZH_8M.bin` | `v5-C(11776B)` | `Sm17ECA134D` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Angxun-X99-A3-V1.2` | 未测 | `A3V12ZH_8M.bin` | `v5-C(11776B)` | `A3v1A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Angxun-X99-DD31-V1.1` | 社区 | `DD31ZH_8M.bin` | `v5-C(11776B)` | `AngxuA134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Angxun-X99-DD41-V1.0` | 未测 | `DD41ZH_8M.bin` | `v5-C(11776B)` | `Dd41A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Angxun-X99-P3` | 未测 | `AXP3ZH_8M.bin` | `v5-C(11776B)` | `Dd41A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Angxun-X99-P8D3` | 未测 | `P8D3ZH_8M.bin` | `v5-C(11776B)` | `P8d3A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Angxun-X99-XD3` | 社区 | `XD3ZH_8M.bin` | `v5-C(11776B)` | `AngxuA134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Angxun-X99M-DM3-V3.2` | 未测 | `AXDM3ZH_8M.bin` | `v5-C(11776B)` | `Js8d3A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `HSGM-X99-PF7` | 社区 | `PF7ZH_8M.bin` | `v5-C(11776B)` | `HSGMXA134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Huananzhi-X99-AD3` | 社区 | `AD3ZH_8M.bin` | `v5-C(11776B)` | `HuanaA134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Huananzhi-X99-AD3-V3.0` | 社区 | `AD3V3ZH_8M.bin` | `v5-C(11776B)` | `Sm17ECA134D` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Huananzhi-X99-BD3` | 未测 | `BD3ZH_8M.bin` | `v5-C(11776B)` | `Bd3A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Huananzhi-X99-CD4-GAMING` | 未测 | `CD4ZH_8M.bin` | `v5-C(11776B)` | `Sm17ECA134D` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Huananzhi-X99-F8-V5.0` | 未测 | `F8ZH_V50_8M.bin` | `v5-C(11776B)` | `F8V50A134Dg` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Huananzhi-X99-F8D-V2.0` | 未测 | `F8DV2ZH_8M.bin` | `v5-C(11776B)` | `F8dv2A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Huananzhi-X99-QD4` | 社区 | `QD4ZH_8M.bin` | `v5-C(11776B)` | `HuanaA134Dig` | 无 | Orig(sigA) | OK | 正常 | OK | - |
| `Huananzhi-X99-T8-V2.0` | 未测 | `T8V20ZH_8M.bin` | `v5-C(11776B)` | `Js8d3A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Huananzhi-X99-T8-V6.0` | 未测 | `T8ZH_V60_8M.bin` | `v5-C(11776B)` | `Sm17A4A134D` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Huananzhi-X99-TF-V3.0-ReBAR-Native` | 自测 | `TFZH_V3R_8M.bin` | `v5-C(11776B)` | `TFV3RA134Dg` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Huananzhi-X99-TF-V6.0` | 未测 | `TFZH_V60_8M.bin` | `v5-C(11776B)` | `Sm17A4A134D` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingsha-X99-8D3` | 未测 | `JS8D3ZH_8M.bin` | `v5-C(11776B)` | `Js8d3A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingsha-X99-D8I-PLUS` | 未测 | `D8IZH_8M.bin` | `v5-C(11776B)` | `D8iA134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingsha-X99-V1.0` | 未测 | `JSV10ZH_8M.bin` | `v5-C(11776B)` | `Js8d3A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingyue-X99-8D3-2.5G` | 未测 | `8D3ZH_8M.bin` | `v5-C(11776B)` | `Sm17C5A134D` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS` | 社区 | `TID3ZH_8M.bin` | `v5-C(11776B)` | `JingyA134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingyue-X99M-GAMING-D3-ARGB` | 未测 | `MGD3ZH_8M.bin` | `v5-C(11776B)` | `Sm17ECA134D` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Jingyue-X99M-GAMING-D4` | 未测 | `MGD4ZH_8M.bin` | `v5-C(11776B)` | `Dd41A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Jingyue-X99M-H-D3` | 未测 | `MHD3ZH_8M.bin` | `v5-C(11776B)` | `Mhd3A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingyue-X99M-PLUS-D3-V4.0` | 未测 | `X99MD3ZH_V40_8M.bin` | `v5-C(11776B)` | `Md3A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingyue-X99M-PLUS-D3-V4.1` | 社区 | `X99MD3ZH_8M.bin` | `v5-C(11776B)` | `JingyA134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingyue-X99M-PLUS-D4-V4.1` | 未测 | `MD4V41ZH_8M.bin` | `v5-C(11776B)` | `Sm17CBA134D` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingyue-X99M-PLUS-D4-V5.X` | 未测 | `X99MZH_8M.bin` | `v5-C(11776B)` | `Sm17CBA134D` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Juxieshi-F-X9D-D4` | 未测 | `FX9D4ZH_8M.bin` | `v5-C(11776B)` | `Dd41A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Juxieshi-X99-K9` | 未测 | `K9D4ZH_8M.bin` | `v5-C(11776B)` | `Dd41A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Kingbox-X99-Ultra-D3` | 未测 | `KBD3ZH_8M.bin` | `v5-C(11776B)` | `Dd41A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Kingbox-X99-Ultra-D4` | 未测 | `KBUD4ZH_8M.bin` | `v5-C(11776B)` | `X9Ud4A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Koenao-X99-D3M4` | 未测 | `D3M4ZH_8M.bin` | `v5-C(11776B)` | `D3m4A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Koenao-X99-EV3` | 未测 | `EV3ZH_8M.bin` | `v5-C(11776B)` | `Sm17CAA134D` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Koenao-X99-EV3-V1.23` | 未测 | `EV3V123ZH_8M.bin` | `v5-C(11776B)` | `Ev3vA134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Koenao-X99-EV3-V2.0` | 未测 | `EV3V2ZH_8M.bin` | `v5-C(11776B)` | `Zxd3A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Koenao-X99D4M4` | 未测 | `D4M4ZH_8M.bin` | `v5-C(11776B)` | `Sm17CAA134D` | 无 | Orig(sigB) | OK | 正常 | OK | - |
| `Koenao-ZX-X99D3-V2.0` | 未测 | `ZXD3V2ZH_8M.bin` | `v5-C(11776B)` | `Zxd3A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Koenao-ZX-X99D3-V2.0-X99D3201` | 未测 | `XD3201ZH_8M.bin` | `v5-C(11776B)` | `Zxd3A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Soyo-X99E-D3` | 未测 | `X99ED3ZH_8M.bin` | `v5-C(11776B)` | `SoyoA134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |

## 三、收敛状态与实机验证闭环

1. **`A134C001` `MSR 0x620` 修复与 `v5-C` 统一发布**
   - 全部 `v5` 主镜像、`_DEF` 镜像与可选 `*_V5` 镜像已统一使用修复 `[6:0]=MAX_RATIO` / `[14:8]=MIN_RATIO` 后的 C 编译版 `v5-C` 构建（含 `Soyo-X99E-D3` 独立 `SoyoA134Dig` 诊断变量，以及 6 款早期 `v5-early` 升级）。
2. **活跃 NVRAM（`FV0/FV1` 与链表尾节点）全同步与归零恢复**
   - 全部 45 款主板活跃 `FV0/FV1` 的 `StdDefaults` 与 `Setup`/`IntelSetup` 活跃尾节点均已全量恢复并对齐 `StdDefaults`（清除实机备份尾节点残留的旧机历史设置，0 字节差异），首刷即可按干净默认生效无需依赖清 CMOS。
3. **`PpmInitialize` 与 PE CheckSum 统一收口**
   - 全部 43 款适用主板主镜像已统一应用 3 点补丁并重算 PE OptionalHeader `CheckSum`；仅 2 款特殊兼容性主板（`Huananzhi-X99-QD4`、`Koenao-X99D4M4`）保留原厂 `PpmInitialize` 搭配 `A134C001` v5.1。
4. **使用 `tools/SNOWMOD_DIAG.bat` 打通实机反馈闭环**
   - 玩家在 Windows 下以管理员运行 `tools/SNOWMOD_DIAG.bat` 即可免 UEFI Shell 读取 `*A134D`/`*Dig`/`*Log` 运行态变量、GPT/UEFI 与 `mcupdate` 旁路状态，用于加速完成剩余 36 款未实机主板的验证。
