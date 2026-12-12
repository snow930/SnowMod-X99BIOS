<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/brand/snowmod-logo-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/brand/snowmod-logo-light.png">
    <img alt="SnowMod - X99BIOS" src="assets/brand/snowmod-logo-light.png" width="260">
  </picture>

  <h1>Snow X99 定制 BIOS（SnowMod-X99BIOS）</h1>

  <p>🌐 <strong>中英对照与批注菜单</strong> · ⚡ <strong>全动态鸡血与 IA/CLR/SA 三路独立调压</strong> · 🔓 <strong>隐藏菜单解锁</strong> · 🚀 <strong>原生 ReBAR 开箱即用</strong> · 🛠️ <strong>一键刷写套件</strong></p>

  <p>
    <strong>系列简称</strong>：<strong>Snow X99</strong> ｜ <strong>GitHub 仓库</strong>：<a href="https://github.com/snow930/SnowMod-X99BIOS">snow930/SnowMod-X99BIOS</a> ｜ <strong>官网门户</strong>：<a href="https://snow930.github.io/">snow930.github.io</a>（<a href="https://snow930.github.io/boards/">固件库</a> · <a href="https://snow930.github.io/guides/">教程</a> · <a href="https://snow930.github.io/changelog/">更新公告</a>）<br>
    更新记录：<a href="CHANGELOG.md">CHANGELOG.md</a> ｜ English version: <a href="README_EN.md">README_EN.md</a>
  </p>

  <p>
    <a href="https://github.com/snow930/SnowMod-X99BIOS/releases/latest"><img src="https://img.shields.io/github/v/release/snow930/SnowMod-X99BIOS?style=flat-square&label=release" alt="Latest Release"></a>
    <a href="https://github.com/snow930/SnowMod-X99BIOS/releases"><img src="https://img.shields.io/github/downloads/snow930/SnowMod-X99BIOS/total?style=flat-square&label=downloads" alt="Downloads"></a>
    <a href="https://github.com/snow930/SnowMod-X99BIOS/commits/main"><img src="https://img.shields.io/github/last-commit/snow930/SnowMod-X99BIOS?style=flat-square&label=last%20commit" alt="Last Commit"></a>
    <a href="https://snow930.github.io/community/#untested-boards-title"><img src="https://img.shields.io/badge/✅%20玩家实测打卡-招募墙%20%2F%20反馈-2EA043?style=flat-square" alt="玩家实测打卡"></a>
    <a href="docs/SUPPORT.md"><img src="https://img.shields.io/badge/❤️%20支持项目-Afdian%20%2B%20WeChat-EA4AAA?style=flat-square" alt="Support Project"></a>
  </p>
</div>

**Snow X99**（仓库名：`SnowMod-X99BIOS`）是专为 Intel LGA2011-3（X99）平台打造的深度定制开源 BIOS 系列。基于各品牌原厂 BIOS 进行重构与调优，**免去手动外挂 EFI 鸡血驱动的繁琐流程**，刷入后即可直接在 BIOS 菜单中调节核心/缓存负压与超频参数，提供开箱即用的中英对照与批注式定制固件与一键刷写套件。

---

### ✨ Snow X99 核心特性

* 🌐 **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；主力及新近定制型号（如 AD3、2D3、DD31、精粤全系、科脑全系等）均内置 `SimSun 16px` 点阵字库，全固件 0 缺字。
* ⚡ **全动态鸡血（动态北桥 + 三路 Offset 负压 + 功耗与 S3 唤醒控制）**：默认采用**动态北桥（Dynamic Uncore，`MSR 0x620` 保留低频下限）**，配合 **EIST / C-States 动态变频**与 **IA / CLR / SA 三路 Offset 动态负压**，兼顾轻载低功耗待机与重载核心 TDP 余量；全仓 **45 款主板**（含此前 7 款已验证主板 `X99-AD3`、`X99M-PLUS D3 V4.1`、`X99-TI D3/D4 PLUS`、`X99-XD3`、`X99-DD31 V1.1`、`X99-PF7`、`X99-QD4`）已统一升级至 **`SnowMod v5.1`**（`A134C001` v5.1 + `A134S3Pei` 32 位 XIP S3 唤醒恢复驱动 + 统一 `PpmInitialize` 3 点补丁，仅 `X99-QD4` 与 `X99D4M4` 按实机兼容性保留原厂 `PpmInitialize`；双路主板 `F8D V2.0` / `DD41 V1.0` / `DD31 V1.1` / `精粤 8D3/2.5G` / `劲鲨 8D3` / `劲鲨 X99 V1.0` 搭配同步升级 `Tau` 镜像的 `*MpAll` 伴随驱动），支持在 BIOS 菜单内直接调节 **CPU 核心（IA）**、**缓存/环形总线（CLR）** 与 **非核心/系统代理（SA）** 三路 `[-]` 负压（`5–110 mV`）、IFR `PL1 / PL2`（默认与原厂一致为 **`Auto`**，实际按 CPU 出厂熔丝 TDP 运行；手动指定时上限钳位 `300W / 350W`）、**`PL1 Tau` 长期功耗时间窗口（`1–56s`）**与 **`SVID` 通信直控**，并在支持 S3 的主板上默认开启 S3 唤醒全状态恢复。全仓库收敛基线见 [docs/CONVERGENCE_MATRIX.md](docs/CONVERGENCE_MATRIX.md)，详见下方 [⚡ 深度原理与方案对比](#power-limit-deep-dive)。
* 🔓 **隐藏超频与内存菜单解锁**：开放 `OverClocking Feature`、`Page Policy`、`Memory Training`、`XE Ratio Limit` 及 `Memory Timings & Voltage Override` 等隐藏选项，部分型号同步调优 PCIe ASPM/L1 与内存稳定性默认值。
* 🚀 **原生 ReBAR 为主（免工具）**：绝大多数型号保留或移植官方原生 `PciBus` 引擎，配合 `Above 4G Decoding` 开箱自动启用 Resizable BAR，清 CMOS 不失效；少数早期基底（`X99-TF V3.0` 初版、`X99-PF7`）采用 `ReBarDxe + ReBarState.exe` 方案。
* 🛠️ **微码精简与一键刷写套件**：多款型号已清理冗余 Haswell-EP（`0x306F2`）微码并同步更新 FIT 表（保留 Broadwell-EP V4 微码）；全系目录均随附 16MB `.ROM` 与 8MB `*_8M.bin` 双固件、FPT 工具、`*_BIOS_ONLY.bat` / `*_FULL.bat` 一键脚本及 `WIN11_MCUPDATE_TOGGLE.bat`（Win11 微码开关），`bak/` 目录保留原厂/初始底包供校验与回退。

---

### 📢 最近更新

* **2026-12-12（全仓 45 款主板统一升级 `v5.1`）**：全仓 **45 款主板**（含此前 7 款已验证经典主板，移除冗余 `*_V5` 分支，全系统一为单一 `v5.1`）及 `_DEF` 镜像统一升级至 **`SnowMod v5.1`**（日期 `12/12/2026`）——`PL1 / PL2` 改为与原厂一致的 **`Auto`**（按 `MSR 0x614` CPU 出厂熔丝 TDP 1.0x / 1.2x 自动运行，手动指定时上限 `300W / 350W`；双路同步 Socket 1 PCU CSR `Tau` 镜像）；修复 `PL1 Tau` 时间窗口（`1–56s`）与 `SVID` 通信直控；在 `FV[2]` 注入 32 位 XIP `A134S3Pei` 实现 S3 睡眠唤醒全状态恢复（并在支持 S3 选项的甜点版默认开启 S3）；同步补充供电散热安全警告。
* **2026-12-11（全仓收敛与修复）**：全部 **38 款 `v5` 主镜像**、`_DEF` 及 **7 个可选 `*_V5` 镜像**升级至修复 `MSR 0x620` 动态北桥字节序的 `A134C001` v5-C，统一 `PpmInitialize` 3 点补丁与 PE 校验和，并完成全系 **45 款主板**活跃 NVRAM 同步（`v5` 用户建议按需重刷 8MB BIOS 区；7 款已验证 Classic 主镜像运行稳定无需重刷）。
* **2026-12-11（新增主板与工具）**：新增 [华南金牌 X99-F8D V2.0 双路](Huananzhi-X99-F8D-V2.0/README.md) 与 [科脑 ZX-99EV3 V2.0](Koenao-X99-EV3-V2.0/README.md)；新增 Windows 免 UEFI Shell 诊断脚本 [`tools/SNOWMOD_DIAG.bat`](tools/SNOWMOD_DIAG.bat)，并在下方补充 E5 熔丝功耗墙与动态北桥深度对比。
* **2026-12-10**：新增 [科脑 ZX-X99D3 V2.0（`X99D3201`）](Koenao-ZX-X99D3-V2.0-X99D3201/README.md)、[科脑 ZX-X99D3 V2.0](Koenao-ZX-X99D3-V2.0/README.md) 与 [昂迅 X99-A3 V1.2](Angxun-X99-A3-V1.2/README.md)。
* **2026-12-09**：新增 [科脑 X99-EV3 V1.23](Koenao-X99-EV3-V1.23/README.md)；标记 [华南金牌 X99-AD3 V3.0](Huananzhi-X99-AD3-V3.0/README.md) 为 `✅ 社区已实测`。
* **2026-12-07 ～ 12-08**：全系新增 `_DEF` 原版默认伴随版（开启 CSM 兼容无 GOP 老显卡）；批量新增 13 款主板，并将 `X99-TF V3R` 等升级至 `SnowMod v5`。

> 👉 [查看完整更新记录（CHANGELOG.md）](CHANGELOG.md) ｜ [官网更新公告 ↗](https://snow930.github.io/changelog/) ｜ [全仓收敛审计基线](docs/CONVERGENCE_MATRIX.md)

---

### 🚀 3 步快速开始

1. **核对型号**：在下表点击你的主板型号，确认硬件版本与注意事项（**华南 TF V1/V2/V3 严禁与 V6.0 互刷**）。
2. **下载套件**：点击对应行的 **[刷写套件]** 下载 `*-flash-kit.zip`（内含 8MB/16MB 固件、FPT 工具及 Win11 微码开关）。
3. **一键刷写**：解压后**右键以管理员身份运行 `*_BIOS_ONLY.bat`**（仅刷 8MB BIOS 区，保留原机 ME/MAC 且风险最低），重启进 BIOS 载入默认设置即可。

> ✅ **玩家实测打卡与反馈入口**：刷入成功或遇到任何问题？欢迎反馈你的实机配置与点亮结果，帮助将 `⚠️ 未实机测试` 升级为 `✅ 社区已实测`！
> - **免登录图文打卡（推荐，无需 GitHub 账号）**：进入 Windows 后可运行套件内的 [`SNOWMOD_DIAG.bat`](tools/SNOWMOD_DIAG.bat)（只读生成脱敏硬件/微码/ReBAR/`*Dig` 体检摘要并自动复制剪贴板），再点击下表对应主板的 **「打卡反馈」** 直达官网主板页底部免登录打卡区粘贴提交，或浏览 [待实测主板招募墙](https://snow930.github.io/community/#untested-boards-title)
> - **GitHub Discussions（上传 `.zip` 备份/日志）**：[提交实测打卡贴 ↗](https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1-board-check-in&title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E4%B8%BB%E6%9D%BF%E5%93%81%E7%89%8C%E4%B8%8E%E5%9E%8B%E5%8F%B7+%28%24FID%29&body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%0A-+FID%EF%BC%9A%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2F%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0)（支持直接拖拽截图与备份压缩包）
> - **提交原厂 BIOS 求适配**：[发起求适配贴 ↗](https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=%E9%80%82%E9%85%8D%E9%9C%80%E6%B1%82-board-requests&title=%5B%E6%B1%82%E9%80%82%E9%85%8D%5D+%E4%B8%BB%E6%9D%BF%E5%93%81%E7%89%8C%E4%B8%8E%E5%9E%8B%E5%8F%B7+%28%24FID%29&body=%23%23+%E4%B8%BB%E6%9D%BF%E4%BF%A1%E6%81%AF%0A-+%E5%93%81%E7%89%8C%E4%B8%8E%E5%9E%8B%E5%8F%B7%EF%BC%9A%0A-+FID%EF%BC%88%E5%A6%82%E5%B7%B2%E6%9C%89%EF%BC%89%EF%BC%9A%0A-+PCB+%E5%9E%8B%E5%8F%B7%E4%B8%8E%E7%89%88%E6%9C%AC%EF%BC%9A%E8%AF%B7%E6%8F%90%E4%BE%9B+PCB+%E4%B8%9D%E5%8D%B0%E5%8F%8A%E6%B8%85%E6%99%B0%E7%85%A7%E7%89%87%0A-+CPU+%2F+%E5%86%85%E5%AD%98+%2F+%E6%98%BE%E5%8D%A1%E9%85%8D%E7%BD%AE%EF%BC%9A%0A%0A%23%23+%E5%8E%9F%E5%8E%82+BIOS%0A-+%E5%8E%9F%E5%8E%82+BIOS+%E7%89%88%E6%9C%AC%E4%B8%8E%E4%B8%8B%E8%BD%BD%E5%9C%B0%E5%9D%80%EF%BC%9A%0A-+%E5%8E%9F%E5%8E%82+BIOS+%E6%96%87%E4%BB%B6%EF%BC%9A%E8%AF%B7%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E5%90%8E%E4%B8%8A%E4%BC%A0%0A-+%E5%BD%93%E5%89%8D+BIOS+%E5%AD%98%E5%9C%A8%E7%9A%84%E9%97%AE%E9%A2%98%EF%BC%9A%0A%0A%23%23+%E5%A4%87%E4%BB%BD%E4%B8%8E%E9%80%82%E9%85%8D%E9%9C%80%E6%B1%82%0A-+%E6%98%AF%E5%90%A6%E5%B7%B2%E4%BD%BF%E7%94%A8%E7%BC%96%E7%A8%8B%E5%99%A8%E5%AE%8C%E6%95%B4%E5%A4%87%E4%BB%BD%EF%BC%9A%0A-+%E5%A4%87%E4%BB%BD%E6%96%87%E4%BB%B6%EF%BC%9A%E8%AF%B7%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E5%90%8E%E4%B8%8A%E4%BC%A0%EF%BC%8C%E5%88%B7%E5%86%99%E5%89%8D%E5%8A%A1%E5%BF%85%E4%BF%9D%E7%95%99%E5%8E%9F%E5%8E%82%E5%A4%87%E4%BB%BD%0A-+%E5%B8%8C%E6%9C%9B%E9%80%82%E9%85%8D%E7%9A%84%E5%8A%9F%E8%83%BD%EF%BC%9A%0A-+%E5%85%B6%E4%BB%96%E8%AF%B4%E6%98%8E%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A) ｜ **Bug / 异常反馈**：[提交 GitHub Issue ↗](https://github.com/snow930/SnowMod-X99BIOS/issues/new)
> - **图形化固件检索 & 教程站**：[固件库](https://snow930.github.io/boards/) · [防变砖图文教程](https://snow930.github.io/guides/) · [更新公告](https://snow930.github.io/changelog/)

---

### 🏷️ 命名与版本约定

本仓库所有 `V3R` 等版本号均指**本仓库魔改版**，并非主板厂商原厂版本号：

* **固件镜像**：`<主板代号>ZH[_版本].ROM`（16MB 整片固件）与 `<主板代号>ZH[_版本]_8M.bin`（8MB 纯 BIOS 区，推荐优先刷写），例如 `TFZH_V3R.ROM` / `TFZH_V3R_8M.bin`。
  * **原版默认版（`*_DEF.ROM` / `*_DEF_8M.bin`）**：仓库全部 45 款主板均额外提供 **`_DEF`** 伴随版——完整保留 SimSun 16px 点阵字库、`A134C001`/双路调压、微码精简、原生 ReBAR 与隐藏菜单解锁等全部魔改功能，同时**将四重默认存储全量恢复为原厂默认设置**（默认开启 CSM、关闭 Above 4G/ReBAR 等），专为**关闭 CSM 后无法显示的老显卡 / 无 GOP 显卡**提供开箱兼容。运行任意 `FLASH_WINDOWS_*.bat` 或 DOS `X_*.bat` 均可交互选择甜点默认版或原版默认版。
* **一键刷写套件**：`X99-<型号>-flash-kit.zip`（`*_BIOS_ONLY.bat` 仅刷 8MB BIOS 区；`*_FULL.bat` / `FLASH_WINDOWS.bat` 整片 16MB 刷写）。
* **ReBAR 方案**：
  * **原生（免工具）**：原生 `PciBus` 引擎，联动 `Above 4G Decoding` 开机自动生效。
  * **ReBarDxe + 工具**：外挂驱动方案，清 CMOS 后需重新运行 `ReBarState.exe`。
* **原厂基底备份（`bak/`）**：各主板目录内的 `bak/` 文件夹均存放对应原厂（或初始汉化底包）BIOS，供前 8MB IFD/ME 校验对比与回退使用。

---

### 📋 支持主板一览（共 10 品牌 / 45 款主板）

#### 华南金牌 (Huananzhi)（11）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md"><strong>X99-TF V3.0</strong>（⭐V3R 原生版 · TF V1/V2/V3 推荐 · 移植 V6.0 原生 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 已实机验证</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3R-ReBAR-Native/X99-TF-V3R-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-tf-v3-0-rebar-native/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-TF-V6.0/README.md"><strong>X99-TF V6.0</strong>（<code>HN368001</code> · 2026-04-17 · 原生 ReBAR · 华南 X99-TF V1/V2/V3 与 V6.0 硬件设计不同，严禁互刷）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V6.0/X99-TF-V60-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-tf-v6-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-T8-V6.0/README.md"><strong>X99-T8 GAMING V6.0</strong></a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V6.0/X99-T8-V60-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-t8-v6-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-T8-V2.0/README.md"><strong>X99-T8 GAMING V2.0</strong>（老款初版 · <code>G3X99916</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V2.0/X99-T8-V2.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-t8-v2-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-AD3/README.md"><strong>X99-AD3</strong>（10相供电 V1/V2 通用 / V4.4 · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V4.4/X99-AD3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-ad3/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-AD3-V3.0/README.md"><strong>X99-AD3 V3.0</strong>（6相供电 · <code>X9AD3010</code>）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V3.0/X99-AD3-V3.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-ad3-v3-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-BD3/README.md"><strong>X99-BD3</strong>（<code>V1.35</code> / <code>X9BD3011</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD3/X99-BD3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-bd3/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-QD4/README.md"><strong>X99-QD4 V1.0</strong>（<code>H81X9903</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V1.0/X99-QD4-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-qd4/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-F8-V5.0/README.md"><strong>X99-F8 V5.0</strong>（<code>G3X99916</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8-V5.0/X99-F8-V5.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-f8-v5-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-F8D-V2.0/README.md"><strong>X99-F8D V2.0 双路</strong>（<code>F8DV27 / X9F8D006</code> · 双路同步 + 移植 <code>F8DV311</code> 原生 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Huananzhi-X99-F8D-V2.0/Huananzhi-X99-F8D-V2.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-f8d-v2-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-CD4-GAMING/README.md"><strong>X99-CD4 GAMING V1.0</strong>（<code>X9CD4002</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CD4-GAMING/X99-CD4-GAMING-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-cd4-gaming/#checkin">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 精粤 (Jingyue)（9）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D4-V4.1/README.md"><strong>X99M-PLUS D4 V4.1</strong>（<code>X9MP2009</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/X99M-PLUS-D4-V4.1-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-plus-d4-v4-1/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D4-V5.X/README.md"><strong>X99M-PLUS D4 V5.X</strong></a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V5.X/X99M-PLUS-D4-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-plus-d4-v5-x/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D3-V4.0/README.md"><strong>X99M-PLUS D3 V3.1 / V4.0</strong>（<code>X9MP2004</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.0/X99M-PLUS-D3-V4.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-plus-d3-v4-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D3-V4.1/README.md"><strong>X99M-PLUS D3 V4.1 / V4.2</strong>（<code>X9MP2009</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.1/X99M-PLUS-D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-plus-d3-v4-1/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99-8D3-2.5G/README.md"><strong>X99-8D3 / 2.5G</strong>（双路主板）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8D3-2.5G/X99-8D3-2.5G-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99-8d3-2-5g/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/README.md"><strong>X99-TI D3 PLUS / TI D4 PLUS</strong>（D4 兼容）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TI-D3-PLUS/X99-TI-D3-PLUS-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99-ti-d3-plus-ti-d4-plus/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-GAMING-D3-ARGB/README.md"><strong>X99M GAMING D3/ARGB</strong></a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D3-ARGB/X99M-GAMING-D3-ARGB-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-gaming-d3-argb/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-GAMING-D4/README.md"><strong>X99M GAMING D4</strong>（<code>X9MPA002</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4/X99M-GAMING-D4-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-gaming-d4/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-H-D3/README.md"><strong>X99M-H D3</strong>（<code>X99H8816</code> · 重定位原生 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-H-D3/X99M-H-D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-h-d3/#checkin">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 昂迅 (Angxun)（8）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Angxun-X99-XD3/README.md"><strong>X99-XD3</strong></a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD3-V2.11/X99-XD3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-xd3/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-2D3-V1.02/README.md"><strong>X99-2D3 V1.02</strong></a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.02/X99-2D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-2d3-v1-02/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-DD31-V1.1/README.md"><strong>X99-DD31 V1.1</strong>（双路主板）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD31-V1.1/X99-DD31-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-dd31-v1-1/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-DD41-V1.0/README.md"><strong>X99-DD41 V1.0</strong>（双路主板 / <code>X9D41005</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD41-V1.0/X99-DD41-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-dd41-v1-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-P8D3/README.md"><strong>X99-P8D3</strong>（<code>V2.2</code> / <code>XP8D3005</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P8D3/X99-P8D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-p8d3/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-P3/README.md"><strong>X99-P3</strong>（<code>V5.23</code> / <code>X99P3005</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V5.23/X99-P3-V5.23-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-p3/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99M-DM3-V3.2/README.md"><strong>X99M-DM3 V3.2</strong>（<code>X9DM3008</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-DM3-V3.2/X99M-DM3-V3.2-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99m-dm3-v3-2/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-A3-V1.2/README.md"><strong>X99-A3 V1.2</strong>（<code>X99A3004</code> · 2024-03-14 · 原厂原生 ReBAR + <code>0x03F0</code> 双门防灰显）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Angxun-X99-A3-V1.2/Angxun-X99-A3-V1.2-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-a3-v1-2/#checkin">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 科脑 (KOENAO)（7）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Koenao-X99D4M4/README.md"><strong>X99D4M4</strong>（<code>ZX-X99D4M4 V1.13</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D4M4-V1.13/X99-D4M4-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-x99d4m4/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99-EV3-V1.23/README.md"><strong>X99-EV3 V1.23</strong>（<code>ZX-99EV3 V1.23</code> · 实机 <code>X99-TF / GHX99014</code> 通刷底包 · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.23/X99-EV3-V1.23-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-x99-ev3-v1-23/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99-EV3/README.md"><strong>X99-EV3</strong>（<code>ZX-99EV3 V1.51</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.51/X99-EV3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-x99-ev3/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99-EV3-V2.0/README.md"><strong>X99-EV3 V2.0</strong>（<code>ZX-99EV3 V2.0 / 99EV3408</code> · 原厂原生 ReBAR + <code>0x0081</code> 时序菜单）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99-EV3-V2.0/Koenao-X99-EV3-V2.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-x99-ev3-v2-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99-D3M4/README.md"><strong>X99-D3M4</strong>（<code>X99M4005</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D3M4/X99-D3M4-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-x99-d3m4/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-ZX-X99D3-V2.0/README.md"><strong>ZX-X99D3 V2.0</strong>（<code>JX9D3205</code> · 2026-09-17 公包 · 原厂原生 ReBAR + <code>0x0081</code> 时序菜单）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0/Koenao-ZX-X99D3-V2.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-zx-x99d3-v2-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-ZX-X99D3-V2.0-X99D3201/README.md"><strong>ZX-X99D3 V2.0 (X99D3201)</strong>（2025-10-13 原厂版 · 原厂原生 ReBAR + <code>0x0081</code> 时序菜单）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0-X99D3201/Koenao-ZX-X99D3-V2.0-X99D3201-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-zx-x99d3-v2-0-x99d3201/#checkin">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 劲鲨 (JINGSHA)（3）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Jingsha-X99-8D3/README.md"><strong>X99-8D3</strong>（双路主板 / <code>KLX99017</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-8D3/Jingsha-X99-8D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingsha-x99-8d3/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingsha-X99-D8I-PLUS/README.md"><strong>X99-D8I+</strong>（<code>X99-D007</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D8I-PLUS/X99-D8I-PLUS-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingsha-x99-d8i-plus/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingsha-X99-V1.0/README.md"><strong>X99 V1.0</strong>（<code>KLX99018</code> · 同源移植 ReBAR + <code>Js8d3MpAll</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-V1.0/Jingsha-X99-V1.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingsha-x99-v1-0/#checkin">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 火神革命 (HSGM)（1）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="HSGM-X99-PF7/README.md"><strong>X99-PF7</strong>（NATIVE 版同源移植 ReBAR）</a></td>
      <td>原生（免工具）/ ReBarDxe 双版</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-PF7-2021.06/X99-PF7-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/hsgm-x99-pf7/#checkin">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 黑金刚 (KINGBOX)（2）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Kingbox-X99-Ultra-D4/README.md"><strong>X99 Ultra D4</strong>（<code>X9UD4001</code> · 仅 8MB BIOS 区）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D4/Kingbox-X99-Ultra-D4-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/kingbox-x99-ultra-d4/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Kingbox-X99-Ultra-D3/README.md"><strong>X99Ultra-D3</strong>（<code>X9UD3001</code> · 仅 8MB BIOS 区，兼容 <code>X99Ultra-V2.0-D3</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D3/Kingbox-X99-Ultra-D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/kingbox-x99-d3/#checkin">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 梅捷 (SOYO)（1）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Soyo-X99E-D3/README.md"><strong>SY-X99E-D3</strong>（<code>X9P31003</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Soyo-X99E-D3/Soyo-X99E-D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/soyo-x99e-d3/#checkin">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 巨械师 (MACHINIST)（2）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Juxieshi-X99-K9/README.md"><strong>X99-K9 D4</strong>（<code>X9XK9008</code> / <code>V5.2</code> · 修复 FIT 偏移）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-K9/Juxieshi-X99-K9-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/juxieshi-x99-k9/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Juxieshi-F-X9D-D4/README.md"><strong>F-X9D-D4</strong>（<code>FX9D1001</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-F-X9D-D4/Juxieshi-F-X9D-D4-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/juxieshi-f-x9d-d4/#checkin">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 爱国者 (aigo)（1）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Aigo-X99-D3MAX/README.md"><strong>X99-D3MAX</strong>（<code>X9MD3001</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99-D3MAX/Aigo-X99-D3MAX-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/aigo-x99-d3max/#checkin">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

> **验证状态说明**：`已实机验证` = 作者本人实机刷写验证；`社区已实测` = B站网友 / 群友实机反馈通过；`未实机测试` = 暂无实机反馈。  
> 📢 **诚邀实机打卡**：如果你成功刷入并点亮了列表中标记 `⚠️ 未实机测试`（或任意型号）的固件，欢迎前往 **[待实测主板招募墙](https://snow930.github.io/community/#untested-boards-title)** 或 **[GitHub Discussions](https://github.com/snow930/SnowMod-X99BIOS/discussions)** 提交 CPU / 内存 / 显卡配置与截图（如支持 ReBAR、全核睿频、负压参数等），确认后将点亮标记为 `✅ 社区已实测`！

<details>
<summary>🔍 点击展开：各主板详细基底、微码、镜像直链与调优清单</summary>

**⭐ Huananzhi-X99-TF-V3.0-ReBAR-Native**（`V3R`）— [`Huananzhi-X99-TF-V3.0-ReBAR-Native/`](Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md)，镜像 `TFZH_V3R.ROM` / `TFZH_V3R_8M.bin`
- 主板：华南金牌 X99-TF V3.0 主板（社区反馈兼容 V1/V2，禁刷 V6）
- 下载：[8MB 镜像][V3R-8M] · [16MB 镜像][V3R-16M] · [完整刷写套件（一键刷写）][V3R-KIT]
- 基底：`TFV30JX.bin` + 移植官方 `TFV60` 的 `PciBus`；E5 v4 微码保留 `0x0B000038`
- ReBAR：原生引擎，开机自动生效；`高级 → PCI 子系统设置` 内有独立开关，免 `ReBarState.exe`
- 亮点：完整保留 V3.0 网卡 / NVMe / NCT5532D 风扇温度监控，已升级 **SnowMod v5**（`A134C001` v5 IA/CLR/SA 三路 `5–110 mV` 负压、默认 `[-]` 符号、IFR PL1/PL2 + PCU CSR `0x0A0040E8/EC` 同步、`PpmInitialize` 3 点防锁、解锁 `Form 0x3C0`/`CPU C State`，实机诊断 `TFV3RA134Dg = 0x000013BE`）并同步 V6.0 PCIe L1/ASPM 与内存稳定性默认项

**Huananzhi-X99-TF-V6.0** — [`Huananzhi-X99-TF-V6.0/`](Huananzhi-X99-TF-V6.0/README.md)，镜像 `TFZH_V60.ROM` / `TFZH_V60_8M.bin`
- 主板：华南金牌 X99-TF V6.0（`$FID = HN368001`，2026-04-17，Intel C612，16 MB SPI Flash；**与 X99-TF V1/V2/V3 硬件设计不同，严禁互刷**）
- 下载：[8MB 镜像][TF60-8M] · [16MB 镜像][TF60-16M] · [完整刷写套件（一键刷写）][TF60-KIT]（⚠️ 暂未实机测试）
- 基底：官方 `TFV60.bin`（2026-04-17）；清理 `0x306F2` 并同步 `FIT`（保留 `MPDT`），E5 v4 微码保留 `0x0B00002E`
- ReBAR：官方原生 `PciBus`（`Setup[0x42]` / `Setup[0x43]`，免工具）；甜点版另将 `Storage / Video / Other PCI OpROM` 设为 `UEFI`，`_DEF` 版回退 `CSM Enabled` / `Legacy OpROM` / `Above 4G+ReBAR Disabled`
- 亮点：`A134C001` v5（`IntelSetup=0x17A4`，IA/CLR/SA 三路 `[-]` 负压 + `MSR 0x610`/PCU CSR `0x0A0040E8/EC` 同步，`PpmInitialize` 保持原厂同 `T8-V6.0`，⚠️ RAPL 覆盖保护待实机验证）+ 隐藏超频/降压与内存菜单解锁 + `SnowMod-X99BIOS` 品牌印记（`SnowModBrandDxe` `SnowMod-TF-V60` + `AMITSE` 顶底栏，原厂 `DAF4BF89` 逐字节保留）+ SimSun 16px 双语菜单（0 缺字）

**Huananzhi-X99-T8-V6.0** — [`Huananzhi-X99-T8-V6.0/`](Huananzhi-X99-T8-V6.0/README.md)，镜像 `T8ZH_V60.ROM` / `T8ZH_V60_8M.bin`
- 主板：华南金牌 X99-T8 GAMING V6.0 主板
- 下载：[8MB 镜像][T8-8M] · [16MB 镜像][T8-16M] · [完整刷写套件（一键刷写）][T8-KIT]（⚠️ 暂未实机测试）
- 基底：官方 `T8V60.bin`（2026-04-17）；E5 v4 微码保留 `0x0B00002E`
- ReBAR：官方原生 `PciBus`（免工具）
- 亮点：X99-T8 V6.0 专属魔改套件，随附新版 `fparts.txt`；原厂 `X99-T8` DMI 保留；`A134C001` v5（`IntelSetup=0x17A4`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频/降压与内存菜单

**Huananzhi-X99-AD3** — [`Huananzhi-X99-AD3/`](Huananzhi-X99-AD3/README.md)，镜像 `AD3ZH.ROM` / `AD3ZH_8M.bin`
- 主板：华南金牌 X99-AD3（10相供电版，V1/V2 通用 / V4.4）主板
- 下载：[8MB 镜像][AD3-8M] · [16MB 镜像][AD3-16M] · [完整刷写套件（一键刷写）][AD3-KIT]（✅ 社区已实测：超频/鸡血、原生 ReBAR 及内存时序手动调节均已实测通过）
- 基底：官网 `AD3V44.bin`（2023-03-01，`$FID = X9AD3008`）；清理 `0x306F2 rev 0x3D` 微码并前移对齐后更新 `FIT`（保留 `MPDT`），E5 v4 微码保留 `0x0B000038`
- ReBAR：移植同源原生 `PciBus`（直接绑定至 `大于 4G 地址解码 / Above 4G Decoding` 单开关联动：BIOS 菜单中“大于 4G 地址解码”下方无独立 ReBAR 选项属正常设计，默认已开启且禁用 CSM，进系统看 GPU-Z 即可验证，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库 + 主镜像保留已实测经典 `A134C001`（`IntelSetup=0x17CB`，IA/CLR 双路负压）+ 解锁 `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` 及 `Memory Timings & Voltage Override` + 四重默认值同步调优；另附可选 `AD3ZH_V5.ROM` / `AD3ZH_V5_8M.bin`（v5 IA/CLR/SA 三路负压 + PCU CSR `0x0A0040E8/EC`，⚠️ 暂未实机测试）

**Angxun-X99-XD3** — [`Angxun-X99-XD3/`](Angxun-X99-XD3/README.md)，镜像 `XD3ZH.ROM` / `XD3ZH_8M.bin`
- 主板：昂迅 X99-XD3 主板
- 下载：[8MB 镜像][XD3-8M] · [16MB 镜像][XD3-16M] · [完整刷写套件（一键刷写）][XD3-KIT]
- 基底：汉化底包 `X9XD3003_ZH_16M.bin`（V2.11）；E5 v4 微码保留 `0x0B000038`
- ReBAR：官方原生 `PciBus`（免工具）
- 亮点：主镜像保留已实测全动态经典 `A134C001`（`IntelSetup=0x17EC`）+ IA/CLR 独立调压 + 原生 ReBAR + 解锁隐藏超频/降压与内存菜单；另附可选 `XD3ZH_V5.ROM` / `XD3ZH_V5_8M.bin`（v5 IA/CLR/SA 三路负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`，⚠️ 暂未实机测试）

**Angxun-X99-2D3-V1.02** — [`Angxun-X99-2D3-V1.02/`](Angxun-X99-2D3-V1.02/README.md)，镜像 `2D3ZH.ROM` / `2D3ZH_8M.bin`
- 主板：昂迅 X99-2D3 V1.02 主板
- 下载：[8MB 镜像][2D3-8M] · [16MB 镜像][2D3-16M] · [完整刷写套件（一键刷写）][2D3-KIT]（⚠️ 暂未实机测试）
- 基底：官方 `X92D3006.bin`（V1.02 TPM，2026-07-08）；E5 v4 微码保留 `0x0B000038`
- ReBAR：官方原生 `PciBus`（免工具）
- 亮点：中英对照与批注菜单 + 16px 点阵字库 + `A134C001` v5（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频/内存菜单

**Angxun-X99-DD31-V1.1** — [`Angxun-X99-DD31-V1.1/`](Angxun-X99-DD31-V1.1/README.md)，镜像 `DD31ZH.ROM` / `DD31ZH_8M.bin`
- 主板：昂迅 X99-DD31 V1.1 双路主板
- 下载：[8MB 镜像][DD31-8M] · [16MB 镜像][DD31-16M] · [完整刷写套件（一键刷写）][DD31-KIT]
- 基底：官方 `X9D31005.bin`（V1.1 高跑分互刷，2026-01-23）；E5 v4 微码保留 `0x0B000038`
- ReBAR：官方原生 `PciBus`（免工具）
- 亮点：中英对照与批注菜单 + 16px 点阵字库 + 主镜像保留已实测经典 `A134C001` & `Dd31MpAll` 双路全动态鸡血/负压（`IntelSetup=0x17EC`，社区双路 E5-2696 v3 关三核/-70 mV 实测 PVE 双路全核 3.6 GHz 正常）+ 解锁隐藏超频/内存菜单；另附可选 `DD31ZH_V5.ROM` / `DD31ZH_V5_8M.bin`（`A134C001` v5 + `Dd31MpAll_v5` 三路 IA/CLR/SA 负压与双路 PCU CSR，保留原厂 `PpmInitialize`，⚠️ 暂未实机测试）

**Angxun-X99-DD41-V1.0** — [`Angxun-X99-DD41-V1.0/`](Angxun-X99-DD41-V1.0/README.md)，镜像 `DD41ZH.ROM` / `DD41ZH_8M.bin`
- 主板：昂迅 X99-DD41 V1.0 双路主板（`$FID = X9D41005`）
- 下载：[8MB 镜像][DD41-8M] · [16MB 镜像][DD41-16M] · [完整刷写套件（一键刷写）][DD41-KIT]（⚠️ 暂未实机测试）
- 基底：官方 `X9D41005.bin`（V1.0，2024-06-02）；移除 `0x306F2 rev 0x3D` 微码并前移对齐后更新 `FIT`（保留 `MPDT`），E5 v4 微码保留 `0x0B000038`
- ReBAR：同源移植 `Angxun-X99-DD31` 原生 `PciBus`（`GetPolicy` 按 `Setup` 长度 `0x7E→0x7D` 与 33 处字段偏移整体 `-1` 重定位，ReBAR 绑定至 `大于 4G 地址解码`；菜单无独立 ReBAR 选项属正常设计，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库 + `A134C001` v5 & `Dd41MpAll` 双路全动态鸡血/负压（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 5–110 mV + PCU CSR `0x0A0040E8/EC` + `PpmInitialize` 3 补丁）+ 解锁 `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` + 四重默认值同步调优

**HSGM-X99-PF7** — [`HSGM-X99-PF7/`](HSGM-X99-PF7/README.md)，镜像 `PF7ZH.ROM` / `PF7ZH_8M.bin`（`ReBarDxe` 版）及 `PF7ZH_NATIVE.ROM` / `PF7ZH_NATIVE_8M.bin`（原生 `PciBus` 版）
- 主板：火神革命 X99-PF7 主板
- 下载：[8MB 镜像][PF7-8M] · [16MB 镜像][PF7-16M] · [完整刷写套件（一键刷写）][PF7-KIT]
- 基底：汉化底包 `火神革命X99_PF7_ZH_16M.rom`（2021-06-28）；E5 v4 微码保留 `0x0B000038`
- ReBAR：`PF7ZH_NATIVE` 版已移植同源原生 `PciBus` 并绑定 `Above 4G`（免 `ReBarState.exe`，⚠️ 暂未实机测试）；原 `PF7ZH` 版保留 `ReBarDxe` + `ReBarState.exe`（清 CMOS 后需重新运行工具）
- 亮点：按 TF V3.0 / V3R 体系集成经典 `A134C001`（`IntelSetup=0x17CB`，IA/CLR 独立调压）+ 双方案 ReBAR（主镜像保留已实测设置）；另附可选 `PF7ZH_V5*` / `PF7ZH_NATIVE_V5*`（v5 IA/CLR/SA 三路负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`，⚠️ 暂未实机测试）

**Jingyue-X99M-PLUS-D4-V5.X** — [`Jingyue-X99M-PLUS-D4-V5.X/`](Jingyue-X99M-PLUS-D4-V5.X/README.md)，镜像 `X99MZH.ROM` / `X99MZH_8M.bin`
- 主板：精粤 X99M-PLUS D4 V5.X 主板
- 下载：[8MB 镜像][X99M-8M] · [16MB 镜像][X99M-16M] · [完整刷写套件（一键刷写）][X99M-KIT]（⚠️ 暂未实机测试）
- 基底：官网 2024-06-14 版套件原厂 `JGINYUE_X99M.bin`（`$FID = X9MP2014`，同步 `JX_BIOS.bin` 微码清理）；E5 v4 微码保留 `0x0B000038`
- ReBAR：官方原生 `PciBus`（免工具）
- 亮点：中英对照与批注菜单 + 16px 点阵字库 + `A134C001` v5（`IntelSetup=0x17CB`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）替换原固定 -30 mV 驱动 + 解锁隐藏超频/内存菜单 + 默认关闭 ASPM / L1

**Jingyue-X99M-PLUS-D3-V4.0** — [`Jingyue-X99M-PLUS-D3-V4.0/`](Jingyue-X99M-PLUS-D3-V4.0/README.md)，镜像 `X99MD3ZH_V40.ROM` / `X99MD3ZH_V40_8M.bin`
- 主板：精粤 X99M-PLUS D3 V3.1 / V4.0 主板（`$FID = X9MP2004`）
- 下载：[8MB 镜像][X99MD3-V40-8M] · [16MB 镜像][X99MD3-V40-16M] · [完整刷写套件（一键刷写）][X99MD3-V40-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `X9D33104.bin`（2022-02-23，`$FID = X9MP2004`，SMBIOS `V3.1`）；修复错位 `FIT[3..4]` 指针并保留 `MPDT` 与 E5 v4 `0x0B000038`
- ReBAR：移植同源 `X9MP2014` 原生 `PciBus`（绑定至 `大于 4G 地址解码 / Above 4G Decoding` 单开关联动：默认启用且禁用 CSM，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（918 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，取代原包 `XFModE5-30Dxe`，支持 IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC` + `PpmInitialize` 3 补丁）+ 解锁隐藏超频/内存时序菜单（`$SPF` `+15` 平移）+ 四重默认值同步调优

**Jingyue-X99M-PLUS-D3-V4.1** — [`Jingyue-X99M-PLUS-D3-V4.1/`](Jingyue-X99M-PLUS-D3-V4.1/README.md)，镜像 `X99MD3ZH.ROM` / `X99MD3ZH_8M.bin`
- 主板：精粤 X99M-PLUS D3 V4.1/V4.2 主板
- 下载：[8MB 镜像][X99MD3-8M] · [16MB 镜像][X99MD3-16M] · [完整刷写套件（一键刷写）][X99MD3-KIT]（✅ 社区已实测：V4.2 实测一键开启原生 ReBAR 正常）
- 基底：官网 2024-07-03 版套件原厂未鸡血 `JGINYUE_X99M.bin`（`$FID = X9MP2009`，SMBIOS `V4.2`）；移除 `0x306F2 rev 0x3D` 微码并前移对齐后更新 FIT（保留 `MPDT`），E5 v4 微码保留 `0x0B000038`
- ReBAR：移植同源 `X9MP2014` 原生 `PciBus`（直接绑定至 `大于 4G 地址解码 / Above 4G Decoding` 单开关联动：BIOS 菜单中“大于 4G 地址解码”下方无独立 ReBAR 选项属正常设计，默认已开启且禁用 CSM，进系统看 GPU-Z 即可验证，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库 + 主镜像保留已实测经典 `A134C001`（`IntelSetup=0x17CB`，IA/CLR 双路负压）+ 解锁 `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` 及 `Memory Timings & Voltage Override` + 四重默认值同步调优；另附可选 `X99MD3ZH_V5.ROM` / `X99MD3ZH_V5_8M.bin`（v5 IA/CLR/SA 三路负压 + PCU CSR `0x0A0040E8/EC`，⚠️ 暂未实机测试）

**Jingyue-X99-8D3-2.5G** — [`Jingyue-X99-8D3-2.5G/`](Jingyue-X99-8D3-2.5G/README.md)，镜像 `8D3ZH.ROM` / `8D3ZH_8M.bin`
- 主板：精粤 X99-8D3/2.5G 双路主板
- 下载：[8MB 镜像][8D3-8M] · [16MB 镜像][8D3-16M] · [完整刷写套件（一键刷写）][8D3-KIT]（⚠️ 暂未实机测试）
- 基底：官方 `J9984301.bin`（2024-09-20）；E5 v4 微码保留 `0x0B00002E`，清理 `0x306F2` 微码并同步更新 FIT
- ReBAR：官方原生 `PciBus`（免工具）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库 + `A134C001` v5 & `J8d3MpAll` v5 双路全动态鸡血/负压（`IntelSetup=0x17C5`，IA/CLR/SA 三路 `[-]` 负压 + 双路 PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频/内存菜单

**Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS** — [`Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/`](Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/README.md)，镜像 `TID3ZH.ROM` / `TID3ZH_8M.bin`
- 主板：精粤 X99-TI D3 PLUS 主板（兼容 X99-TI D4 PLUS：D4 PLUS 可直接刷入本 D3 PLUS 固件正常使用）
- 下载：[8MB 镜像][TID3-8M] · [16MB 镜像][TID3-16M] · [完整刷写套件（一键刷写）][TID3-KIT]（✅ 社区已实测：TI D3 PLUS 点亮可用；社区反馈 TI D4 PLUS 亦可直接刷入正常使用）
- 基底：官网 2025-08-14 版原厂 `J99TI302.bin`（支持安全启动）；清理 `0x306F2 rev 0x43` 微码与 `FIT[5]`，保留 E5 v4 `0x406F1 rev 0x0B000036`
- ReBAR：官方原生 `PciBus` 开箱默认启用（免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库 + 主镜像保留已实测经典 `A134C001`（`IntelSetup=0x17CA`，IA/CLR 全动态鸡血/负压）+ 解锁 `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` 及 `Memory Timings & Voltage Override` + 四重默认值同步调优；另附可选 `TID3ZH_V5.ROM` / `TID3ZH_V5_8M.bin`（v5 IA/CLR/SA 三路负压 + PCU CSR `0x0A0040E8/EC`，⚠️ 暂未实机测试）

**Jingyue-X99M-GAMING-D3-ARGB** — [`Jingyue-X99M-GAMING-D3-ARGB/`](Jingyue-X99M-GAMING-D3-ARGB/README.md)，镜像 `MGD3ZH.ROM` / `MGD3ZH_8M.bin`
- 主板：精粤 X99M GAMING D3/ARGB 主板（`X9MPS007` / `V3.1`）
- 下载：[8MB 镜像][MGD3-8M] · [16MB 镜像][MGD3-16M] · [完整刷写套件（一键刷写）][MGD3-KIT]（⚠️ 暂未实机测试）
- 基底：官网 `X9MPS007.bin`（2026-03-18，`V3.1`）；移除 `0x306F2 rev 0x3D` 微码并更新 `FIT`（保留 `MPDT`），E5 v4 微码保留 `0x0B000038`
- ReBAR：官方原生 `PciBus` 开箱默认启用（免 `ReBarDxe` 与 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库 + `A134C001` v5（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）取代固定 `Ser8989_DXETurboHack` + 解锁 `OverClocking Feature`/`XE Ratio Limit` + 四重默认值同步调优

**Koenao-X99D4M4** — [`Koenao-X99D4M4/`](Koenao-X99D4M4/README.md)，镜像 `D4M4ZH.ROM` / `D4M4ZH_8M.bin`
- 主板：科脑 X99D4M4（`ZX-X99D4M4 V1.13` / `X99M4004`）主板
- 下载：[8MB 镜像][D4M4-8M] · [16MB 镜像][D4M4-16M] · [完整刷写套件（一键刷写）][D4M4-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `X99D4M4.ROM`（2023-10-30）；清理 `0x306F2 rev 0x43` 微码，保留 `0x406F1 rev 0x0B000036`
- ReBAR：原厂原生 `PciBus` 开箱默认启用（免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库 + `A134C001` v5（`IntelSetup=0x17CA`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁 `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` 及 `Memory Timings & Voltage Override`

**Koenao-X99-EV3-V1.23** — [`Koenao-X99-EV3-V1.23/`](Koenao-X99-EV3-V1.23/README.md)，镜像 `EV3V123ZH.ROM` / `EV3V123ZH_8M.bin`（`SnowMod-EV3-V123`）
- 主板：科脑 / PlexHD X99-EV3（`ZX-99EV3 V1.23` / `GHX99014`）主板
- 下载：[8MB 镜像][EV3V123-8M] · [16MB 镜像][EV3V123-16M] · [完整刷写套件（一键刷写）][EV3V123-KIT]（⚠️ 暂未实机测试）
- 基底：实机备份 `ZX-99EV3_V1.23.bin`（实际为华南 `HUANANZHI X99-TF` / `$FID: GHX99014`，`2019-10-28`，ME `9.1.37.1002`，非科脑原厂底包）；清理 `0x306F2 rev 0x3D` 微码（保留 `MPDT`），保留 E5 v4 `0x406F1 rev 0x0B00002E`
- ReBAR：移植 `TF_V3R` 原生 `PciBus` 并重定位至 `Setup (0x72)`，直接绑定至 `大于 4G 地址解码 / Above 4G Decoding (Setup[0x3A])` 单开关联动（BIOS 菜单中“大于 4G 地址解码”下方无独立 ReBAR 选项属正常设计，默认已开启且禁用 CSM，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（901 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC` + `PpmInitialize` 3 补丁）+ 解锁 `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit`（原厂已开放 `0x0081` 内存时序）+ 四重默认同步（含 `EV3V123ZH_DEF*` 原版默认伴随版）

**Koenao-X99-EV3** — [`Koenao-X99-EV3/`](Koenao-X99-EV3/README.md)，镜像 `EV3ZH.ROM` / `EV3ZH_8M.bin`
- 主板：科脑 / PlexHD X99-EV3（`ZX-99EV3 V1.51` / `A9EV3403`）主板
- 下载：[8MB 镜像][EV3-8M] · [16MB 镜像][EV3-16M] · [完整刷写套件（一键刷写）][EV3-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `ZX-99EV3_V1.51.rom`（2023-03-31）；清理 `0x306F2 rev 0x43` 微码（保留 `MPDT`），保留 `0x406F1 rev 0x0B000036`
- ReBAR：移植 `TF_V3R` 原生 `PciBus`（直接绑定至 `大于 4G 地址解码 / Above 4G Decoding` 单开关联动：BIOS 菜单中“大于 4G 地址解码”下方无独立 ReBAR 选项属正常设计，默认已开启且禁用 CSM，进系统看 GPU-Z 即可验证，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库 + `A134C001` v5（`IntelSetup=0x17CA`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁 `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` 及 `Memory Timings & Voltage Override`

**Huananzhi-X99-BD3** — [`Huananzhi-X99-BD3/`](Huananzhi-X99-BD3/README.md)，镜像 `BD3ZH.ROM` / `BD3ZH_8M.bin`
- 主板：华南金牌 X99-BD3（`V1.35` / `X9BD3011`）主板
- 下载：[8MB 镜像][BD3-8M] · [16MB 镜像][BD3-16M] · [完整刷写套件（一键刷写）][BD3-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `X9BD3011.bin`（2023-11-18）；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000038`
- ReBAR：原厂原生 `PciBus` 开箱默认启用（免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（915 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC` + `PpmInitialize` 3 补丁）+ 解锁隐藏超频菜单与四重默认同步

**Huananzhi-X99-QD4** — [`Huananzhi-X99-QD4/`](Huananzhi-X99-QD4/README.md)，镜像 `QD4ZH.ROM` / `QD4ZH_8M.bin`（`SnowMod-QD4-12`，✅ 社区已实测）
- 主板：华南金牌 X99-QD4 V1.0（`H81X9903`）主板
- 下载：[8MB 镜像][QD4-8M] · [16MB 镜像][QD4-16M] · [完整刷写套件（一键刷写）][QD4-KIT]（✅ 社区实机验证：`E5-2660 v3` 鸡血 + 原生 ReBAR 均正常）
- 基底：官网 `X99-QD4V1.022-10-10.rar` 内 `QD4V10.bin`（2022-10-10）；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000038`
- ReBAR：移植同源原生 `PciBus`（`TF V3R` 同源；该板原厂 `PciBus` 与 `TF V3.0`/`PF7` 逐字节相同且不含 ExtCap `0x15`，故走路径 B），直接绑定至 `大于 4G 地址解码 / Above 4G Decoding` 单开关联动：BIOS 菜单中“大于 4G 地址解码”下方无独立 ReBAR 选项属正常设计，默认已开启且禁用 CSM，进系统看 GPU-Z 即可验证，免 `ReBarState.exe`
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（918 字形）+ 经典 `A134C001` 动态鸡血/IA·CLR 负压 + 原厂 `PpmInitialize` 完整保留（规避 1.2 GHz 锁频）+ 解锁隐藏超频菜单（原厂已开放 `0x0081` 内存时序，`$SPF` 零改动）+ 四重默认同步

**Angxun-X99-P8D3** — [`Angxun-X99-P8D3/`](Angxun-X99-P8D3/README.md)，镜像 `P8D3ZH.ROM` / `P8D3ZH_8M.bin`
- 主板：昂迅 X99-P8D3（`V2.2` / `XP8D3005`）主板
- 下载：[8MB 镜像][P8D3-8M] · [16MB 镜像][P8D3-16M] · [完整刷写套件（一键刷写）][P8D3-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `XP8D3005.bin`（2025-12-30）；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000038`
- ReBAR：原厂原生 `PciBus` 开箱默认启用（免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（919 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC` + `PpmInitialize` 3 补丁）+ 解锁隐藏超频菜单（原厂已开放内存时序）

**Koenao-X99-D3M4** — [`Koenao-X99-D3M4/`](Koenao-X99-D3M4/README.md)，镜像 `D3M4ZH.ROM` / `D3M4ZH_8M.bin`
- 主板：科脑 X99-D3M4（`X99M4005`）主板
- 下载：[8MB 镜像][D3M4-8M] · [16MB 镜像][D3M4-16M] · [完整刷写套件（一键刷写）][D3M4-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `X99D3M4_dump.bin`（2024-03-06）；移除末条 `0x306F2` 并更新 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000036`
- ReBAR：原厂原生 `PciBus` 开箱默认启用（免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（888 字形）+ `A134C001` v5（`IntelSetup=0x17CA`，PCU CSR + `PpmInitialize` 3 补丁）+ 开放 `0x0081` 内存时序（`$SPF` 2,187 处指针 `+15` 平移）

**Jingsha-X99-8D3** — [`Jingsha-X99-8D3/`](Jingsha-X99-8D3/README.md)，镜像 `JS8D3ZH.ROM` / `JS8D3ZH_8M.bin`
- 主板：劲鲨 X99-8D3 双路主板（`KLX99017`）
- 下载：[8MB 镜像][JS8D3-8M] · [16MB 镜像][JS8D3-16M] · [完整刷写套件（一键刷写）][JS8D3-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `X99-8D3.rom`（2019-09-10）；移除 2 份 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000021`
- ReBAR：移植同源 `Koenao-X99D4M4` 原生 `PciBus`（绑定 `Above 4G Decoding` 单开关联动，默认开启且禁用 CSM，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（909 字形）+ `A134C001` v5 + `Js8d3MpAll` 双路伴随驱动（AP MSR + BSP 双路 PCU CSR `0x0A0040E8/EC` 同步 + `PpmInitialize` 3 补丁）+ 开放 `0x0081` 内存时序（`$SPF` 2,110 处指针 `+15` 平移）

**Jingsha-X99-D8I-PLUS** — [`Jingsha-X99-D8I-PLUS/`](Jingsha-X99-D8I-PLUS/README.md)，镜像 `D8IZH.ROM` / `D8IZH_8M.bin`
- 主板：劲鲨 X99-D8I+（`X99-D007`）主板
- 下载：[8MB 镜像][D8I-8M] · [16MB 镜像][D8I-16M] · [完整刷写套件（一键刷写）][D8I-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `Jingsha_X99-D8I-PLUS_orig.rom`（2020-10-17）；移除 2 份 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000021`
- ReBAR：移植同源 `Koenao-X99D4M4` 原生 `PciBus`（绑定 `Above 4G Decoding` 单开关联动，默认开启且禁用 CSM，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（906 字形）+ `A134C001` v5（`IntelSetup=0x17A4`，PCU CSR + `PpmInitialize` 3 补丁）+ 开放 `0x0081` 内存时序（`$SPF` 2,028 处指针 `+15` 平移）

**Huananzhi-X99-F8-V5.0** — [`Huananzhi-X99-F8-V5.0/`](Huananzhi-X99-F8-V5.0/README.md)，镜像 `F8ZH_V50.ROM` / `F8ZH_V50_8M.bin`
- 主板：华南金牌 X99-F8 V5.0（`G3X99916`）主板
- 下载：[8MB 镜像][F8V50-8M] · [16MB 镜像][F8V50-16M] · [完整刷写套件（一键刷写）][F8V50-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `99F8V50.bin`（`G3X99916`，SMBIOS `HUANANZHI / X99-F8 GAMING`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000038`
- ReBAR：移植同源 `TF V3R` 原生 `PciBus` 并重定位 `Setup[0x1E]`（绑定 `Above 4G Decoding`，默认开启且禁用 CSM，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（906 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC` + `PpmInitialize` 3 补丁）+ SnowMod 三层品牌印记 + 解锁隐藏超频菜单与四重默认同步

**Kingbox-X99-Ultra-D4** — [`Kingbox-X99-Ultra-D4/`](Kingbox-X99-Ultra-D4/README.md)，镜像 `KBUD4ZH_8M.bin`
- 主板：黑金刚 KINGBOX X99 Ultra D4（`X9UD4001`，仅 8 MB 纯 BIOS Region）
- 下载：[8MB 镜像][KBUD4-8M] · [完整刷写套件（一键刷写）][KBUD4-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 8 MB 提取底包 `X9UD4001_8M.rom`（SMBIOS `KINGBOX / X99Ultra-D4`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000038`
- ReBAR：原厂原生 `PciBus` 开箱默认启用（免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（917 字形）+ `A134C001` v5（`IntelSetup=0x17EC`，三路 `[-]` 负压 + PCU CSR + `PpmInitialize` 3 补丁）+ 解锁 `OverClocking` 双门防灰显 + 反向 `Overclocking Lock = 1` + SnowMod 三层品牌印记（重渲染 `1920×1080 24bpp` Logo）

**Kingbox-X99-Ultra-D3** — [`Kingbox-X99-Ultra-D3/`](Kingbox-X99-Ultra-D3/README.md)，镜像 `KBD3ZH_8M.bin`
- 主板：黑金刚 KINGBOX X99Ultra-D3（`X9UD3001`，仅 8 MB 纯 BIOS Region，兼容 `X99Ultra-V2.0-D3`）
- 下载：[8MB 镜像][KBD3-8M] · [完整刷写套件（一键刷写）][KBD3-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 8 MB 底包 `X9UD3001_8M.rom`（SMBIOS `KINGBOX / X99Ultra-D3`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000038`
- ReBAR：原厂原生 `PciBus` 开箱默认启用（免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（913 字形）+ `A134C001` v5（`IntelSetup=0x17EC`，三路 `[-]` 负压 + PCU CSR + `PpmInitialize` 3 补丁）+ 解锁 `OverClocking` 双门防灰显 + 反向 `Overclocking Lock = 1` + SnowMod 三层品牌印记（重渲染 `1920×1080 24bpp` Logo）

**Soyo-X99E-D3** — [`Soyo-X99E-D3/`](Soyo-X99E-D3/README.md)，镜像 `X99ED3ZH.ROM` / `X99ED3ZH_8M.bin`
- 主板：梅捷 SOYO SY-X99E-D3（`X9P31003`）
- 下载：[8MB 镜像][X99ED3-8M] · [16MB 镜像][X99ED3-16M] · [完整刷写套件（一键刷写）][X99ED3-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `x9p31003-soyo.bin`（2025-03-26，SMBIOS `SOYO / X99E-D3`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000038`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 双开关开箱启用，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（907 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，三路 `[-]` 负压 + PCU CSR + `PpmInitialize` 3 补丁）+ 解锁隐藏超频/内存/RAPL 菜单 + 反向 `Overclocking Lock = 1` + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记（`1920×1080 8bpp` 灰度 Logo）

**Huananzhi-X99-CD4-GAMING** — [`Huananzhi-X99-CD4-GAMING/`](Huananzhi-X99-CD4-GAMING/README.md)，镜像 `CD4ZH.ROM` / `CD4ZH_8M.bin`
- 主板：华南金牌 X99-CD4 GAMING V1.0（`X9CD4002`，2025-02-12）
- 下载：[8MB 镜像][CD4-8M] · [16MB 镜像][CD4-16M] · [完整刷写套件（一键刷写）][CD4-KIT]（⚠️ 暂未实机测试）
- 基底：原厂量产底包 `X9CD4002.bin`（SMBIOS `HUANANZHI / X99-CD4 GAMING / V1.0`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（906 字形）+ `A134C001` v5（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频/内存/XE 倍频限制菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Huananzhi-X99-AD3-V3.0** — [`Huananzhi-X99-AD3-V3.0/`](Huananzhi-X99-AD3-V3.0/README.md)，镜像 `AD3V3ZH.ROM` / `AD3V3ZH_8M.bin`（`SnowMod-AD3V3-V10`，✅ 社区已实测）
- 主板：华南金牌 X99-AD3 V3.0（6 相供电版，`X9AD3010`，2023-11-21）
- 下载：[8MB 镜像][AD3V3-8M] · [16MB 镜像][AD3V3-16M] · [完整刷写套件（一键刷写）][AD3V3-KIT]（✅ 社区实机验证：[Issue #7](https://github.com/snow930/SnowMod-X99BIOS/issues/7)，`E5-2696 v3` + AMD R9700 32GB + Ubuntu 原生 32G ReBAR 直接生效）
- 基底：官网包 `X99AD3-V4.52023-11-21.rar` 内 `X9AD3010.bin`（SMBIOS `HUANANZHI / X99-AD3 / V4.5`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（907 字形）+ `A134C001` v5（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频/内存/XE 倍频限制菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Jingyue-X99M-PLUS-D4-V4.1** — [`Jingyue-X99M-PLUS-D4-V4.1/`](Jingyue-X99M-PLUS-D4-V4.1/README.md)，镜像 `MD4V41ZH.ROM` / `MD4V41ZH_8M.bin`
- 主板：精粤 X99M-PLUS D4 V4.1（`X9MP2009`，2022-06-15）
- 下载：[8MB 镜像][MD4V41-8M] · [16MB 镜像][MD4V41-16M] · [完整刷写套件（一键刷写）][MD4V41-KIT]（⚠️ 暂未实机测试）
- 基底：官网原厂底包 `JGINYUE_X99M.bin`（SMBIOS `JGINYUE / X99M`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：移植同源 `X9MP2009` 原生 `PciBus` 并绑定 `Above 4G Decoding`（开箱默认启用，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（910 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ `Platform` IFR 注入超频菜单与 `$SPF` 全表偏移重算（+15B，2,110 项）+ 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Angxun-X99-P3** — [`Angxun-X99-P3/`](Angxun-X99-P3/README.md)，镜像 `AXP3ZH.ROM` / `AXP3ZH_8M.bin`
- 主板：昂迅 ANGXUN X99-P3 V5.23（DDR4，`X99P3005`，2025-11-05）
- 下载：[8MB 镜像][AXP3-8M] · [16MB 镜像][AXP3-16M] · [完整刷写套件（一键刷写）][AXP3-KIT]（⚠️ 暂未实机测试）
- 基底：官网包 `X99-P3V5.23_X99_005_2025-11-5.rar` 内 `X99P3005.bin`（SMBIOS `INTEL / X99-P3 / V5.23`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（910 字形）+ `A134C001` v5（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Angxun-X99M-DM3-V3.2** — [`Angxun-X99M-DM3-V3.2/`](Angxun-X99M-DM3-V3.2/README.md)，镜像 `AXDM3ZH.ROM` / `AXDM3ZH_8M.bin`
- 主板：昂迅 ANGXUN X99M-DM3 V3.2（DDR3，`X9DM3008`，2024-07-19）
- 下载：[8MB 镜像][AXDM3-8M] · [16MB 镜像][AXDM3-16M] · [完整刷写套件（一键刷写）][AXDM3-KIT]（⚠️ 暂未实机测试）
- 基底：官网包 `X99M_DM3V3.2_008_2024-7-19.rar` 内 `X9DM3008.bin`（SMBIOS `INTEL / X99-DM3 / V3.2`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（912 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Juxieshi-X99-K9** — [`Juxieshi-X99-K9/`](Juxieshi-X99-K9/README.md)，镜像 `K9D4ZH.ROM` / `K9D4ZH_8M.bin`
- 主板：巨械师 MACHINIST X99-K9 D4（`X9XK9008`，`V5.2`，2025-05-05）
- 下载：[8MB 镜像][K9D4-8M] · [16MB 镜像][K9D4-16M] · [完整刷写套件（一键刷写）][K9D4-KIT]（⚠️ 暂未实机测试）
- 基底：原厂底包 `X99K9D450.bin`（SMBIOS `MACHINST / X99-K9 / V5.2`）；修复原厂 `FIT` Type 0x01 指针 `-0x110` 错位并完整保留 `MPDT`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（911 字形）+ `A134C001` v5（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Juxieshi-F-X9D-D4** — [`Juxieshi-F-X9D-D4/`](Juxieshi-F-X9D-D4/README.md)，镜像 `FX9D4ZH.ROM` / `FX9D4ZH_8M.bin`
- 主板：巨械师 MACHINIST F-X9D-D4（`FX9D1001`，`V1.0`，2026-06-02）
- 下载：[8MB 镜像][FX9D4-8M] · [16MB 镜像][FX9D4-16M] · [完整刷写套件（一键刷写）][FX9D4-KIT]（⚠️ 暂未实机测试）
- 基底：原厂提取底包 `YBIOS.rom`（SMBIOS `MACHINIST / F-X9D / V1.0`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（910 字形）+ `A134C001` v5（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Aigo-X99-D3MAX** — [`Aigo-X99-D3MAX/`](Aigo-X99-D3MAX/README.md)，镜像 `D3MAXZH.ROM` / `D3MAXZH_8M.bin`
- 主板：爱国者 aigo X99-D3MAX（DDR3，`X9MD3001`，2024-11-05）
- 下载：[8MB 镜像][D3MAX-8M] · [16MB 镜像][D3MAX-16M] · [完整刷写套件（一键刷写）][D3MAX-KIT]（⚠️ 暂未实机测试）
- 基底：原厂提取底包 `fullbackup_020826_115501.bin`（SMBIOS `aigo / X99M D3 MAX / V1.1`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（910 字形）+ `A134C001` v5（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Huananzhi-X99-T8-V2.0** — [`Huananzhi-X99-T8-V2.0/`](Huananzhi-X99-T8-V2.0/README.md)，镜像 `T8V20ZH.ROM` / `T8V20ZH_8M.bin`
- 主板：华南金牌 X99-T8 GAMING V2.0（初版老款 DDR3，`G3X99916`，2022-10-29）
- 下载：[8MB 镜像][T8V20-8M] · [16MB 镜像][T8V20-16M] · [完整刷写套件（一键刷写）][T8V20-KIT]（⚠️ 暂未实机测试）
- 基底：官网包 `X99-T8V2.022-10-29.rar` 内 `99T8V20.bin`（SMBIOS `HUANANZHI / X99-T8 GAMING / V2.0`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：移植同源 `G3X99916`（`X99-F8 V5.0`）原生 `PciBus` 并绑定 `Above 4G Decoding`（开箱默认启用，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（921 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Jingyue-X99M-GAMING-D4** — [`Jingyue-X99M-GAMING-D4/`](Jingyue-X99M-GAMING-D4/README.md)，镜像 `MGD4ZH.ROM` / `MGD4ZH_8M.bin`
- 主板：精粤 X99M GAMING D4（DDR4，`X9MPA002`，2024-10-09）
- 下载：[8MB 镜像][MGD4-8M] · [16MB 镜像][MGD4-16M] · [完整刷写套件（一键刷写）][MGD4-KIT]（⚠️ 暂未实机测试）
- 基底：官网官方套件 `JGINYUE_X99M.bin`（SMBIOS `JGINYUE / X99M GAMING D4 / V1.0`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（911 字形）+ `A134C001` v5（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Jingyue-X99M-H-D3** — [`Jingyue-X99M-H-D3/`](Jingyue-X99M-H-D3/README.md)，镜像 `MHD3ZH.ROM` / `MHD3ZH_8M.bin`
- 主板：精粤 X99M-H D3（DDR3，`X99H8816`，2023-07-21）
- 下载：[8MB 镜像][MHD3-8M] · [16MB 镜像][MHD3-16M] · [完整刷写套件（一键刷写）][MHD3-KIT]（⚠️ 暂未实机测试）
- 基底：官网套件内原厂还原底包 `X99MHD3HY.rom`（SMBIOS `JGINYUE / X99M-H D3`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：`capstone` 反汇编重定位原生 `PciBus`（`+0x16` 平移全部 33 处 `Setup[0x6C]` 策略读取，绑定 `Above 4G = Setup[0x34]`，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（903 字形）+ `A134C001` v5（`IntelSetup=0x17A4`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Jingsha-X99-V1.0** — [`Jingsha-X99-V1.0/`](Jingsha-X99-V1.0/README.md)，镜像 `JSV10ZH.ROM` / `JSV10ZH_8M.bin`
- 主板：劲鲨 JINGSHA X99 V1.0（DDR3/ECC，`KLX99018` 2023 新版，2023-04-21）
- 下载：[8MB 镜像][JSV10-8M] · [16MB 镜像][JSV10-16M] · [完整刷写套件（一键刷写）][JSV10-KIT]（⚠️ 暂未实机测试）
- 基底：原厂底包 `jingsha_x99_orig.bin`（SMBIOS `X99-D3 / 1.0`）；移除 3 份 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：移植同源 `KLX99017`（`Jingsha-X99-8D3`）原生 `PciBus` 并绑定 `Above 4G Decoding`（开箱默认启用，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（914 字形）+ `A134C001` v5 + `Js8d3MpAll`（兼容单/双路识别，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Angxun-X99-A3-V1.2** — [`Angxun-X99-A3-V1.2/`](Angxun-X99-A3-V1.2/README.md)，镜像 `A3V12ZH.ROM` / `A3V12ZH_8M.bin`
- 主板：昂迅 ANGXUN X99-A3 V1.2（`$FID = X99A3004`，2024-03-14，SIO `NCT5532D`）
- 下载：[8MB 镜像][A3V12-8M] · [16MB 镜像][A3V12-16M] · [完整刷写套件（一键刷写）][A3V12-KIT]（⚠️ 暂未实机测试）
- 基底：原厂底包 `X99A3004.bin`（SMBIOS `INTEL / X99-A3 / V1.2`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000038`
- ReBAR：原厂原生 `PciBus`（`Setup[0x47]` / `Setup[0x48]`）开箱默认启用（免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（920 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR + `PpmInitialize` 3 补丁）+ 同步解锁 `0x03F0` 双门防灰显（含 `0x13D5==1`）及 `0x007D`/`0x007E`/`0x0381` + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记（`568×151 4bpp` Logo）

**Koenao-ZX-X99D3-V2.0** — [`Koenao-ZX-X99D3-V2.0/`](Koenao-ZX-X99D3-V2.0/README.md)，镜像 `ZXD3V2ZH.ROM` / `ZXD3V2ZH_8M.bin`
- 主板：科脑 KOENAO ZX-X99D3 V2.0（`$FID = JX9D3205`，2026-09-17 商家公包，SIO `NCT6796D`）
- 下载：[8MB 镜像][ZXD3V2-8M] · [16MB 镜像][ZXD3V2-16M] · [完整刷写套件（一键刷写）][ZXD3V2-KIT]（⚠️ 暂未实机测试）
- 基底：原厂公包 `JX9D3205.bin`；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000036`
- ReBAR：原厂原生 `PciBus`（`Setup[0x36]` / `Setup[0x37]`）开箱默认启用（免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（912 字形）+ `A134C001` v5（`IntelSetup=0x17CA`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR + `PpmInitialize` 3 补丁）+ 插入 `Form 0x0081` 时序菜单入口并同步 2,111 处 `$SPF` 指针 + 解锁 `0x03F0`/`0x007D`/`0x007E`/`0x0381` + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记（`568×151 4bpp` Logo）

**Koenao-ZX-X99D3-V2.0-X99D3201** — [`Koenao-ZX-X99D3-V2.0-X99D3201/`](Koenao-ZX-X99D3-V2.0-X99D3201/README.md)，镜像 `XD3201ZH.ROM` / `XD3201ZH_8M.bin`
- 主板：科脑 KOENAO ZX-X99D3 V2.0（`$FID = X99D3201`，2025-10-13 原厂版本，C612 / DDR3 四通道 / SIO `NCT6796D`）
- 下载：[8MB 镜像][XD3201-8M] · [16MB 镜像][XD3201-16M] · [完整刷写套件（一键刷写）][XD3201-KIT]（⚠️ 暂未实机测试）
- 基底：[Issue #10](https://github.com/snow930/SnowMod-X99BIOS/issues/10) 用户实机备份 `ZX99D3.rom`；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000036`
- ReBAR：原厂原生 `PciBus`（`Setup[0x36]` / `Setup[0x37]`）开箱默认启用（免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（904 字形）+ `A134C001` v5（`IntelSetup=0x17CA`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR + `PpmInitialize` 3 补丁）+ 插入 `Form 0x0081` 时序菜单入口并同步 2,111 处 `$SPF` 指针 + 解锁 `0x03F0`/`0x007D`/`0x007E`/`0x0381` + 主/备双 NVRAM 与四重默认同步（含 `_DEF` 伴随版）+ SnowMod 品牌印记（`AMITSE` 顶底栏 + `SnowModBrandDxe`）

**Koenao-X99-EV3-V2.0** — [`Koenao-X99-EV3-V2.0/`](Koenao-X99-EV3-V2.0/README.md)，镜像 `EV3V2ZH.ROM` / `EV3V2ZH_8M.bin`
- 主板：科脑 KOENAO ZX-99EV3 V2.0（`$FID = 99EV3408`，2024-08-29 原厂公包，SIO `NCT5532D`）
- 下载：[8MB 镜像][EV3V2-8M] · [16MB 镜像][EV3V2-16M] · [完整刷写套件（一键刷写）][EV3V2-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `ZX-99EV3_V2.0.rom`；完整保留 `FV_BB` 及 E5 v4 `0x0B000036` 微码（原包已不含 `0x306F2`）
- ReBAR：原厂原生 `PciBus`（`Setup[0x1D]` / `Setup[0x1E]`）开箱默认启用（免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（915 字形）+ `A134C001` v5（`IntelSetup=0x17CA`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR + `PpmInitialize` 3 补丁）+ 插入 `Form 0x0081` 时序菜单入口并同步 2,111 处 `$SPF` 指针 + 解锁 `0x03F0`/`0x007D`/`0x007E`/`0x0381` + 主/备双 NVRAM 与四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Huananzhi-X99-F8D-V2.0** — [`Huananzhi-X99-F8D-V2.0/`](Huananzhi-X99-F8D-V2.0/README.md)，镜像 `F8DV2ZH.ROM` / `F8DV2ZH_8M.bin`
- 主板：华南金牌 HUANANZHI X99-F8D V2.0 双路（`$FID = X9F8D006`，2023-03-22 原厂底包 `F8DV27.bin`）
- 下载：[8MB 镜像][F8DV2-8M] · [16MB 镜像][F8DV2-16M] · [完整刷写套件（一键刷写）][F8DV2-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `F8DV27.bin`（SMBIOS `HUANANZHI / X99-F8D / V2.7`，保留原厂 `GenericSio` / `SioDxeInit` / `RTLG+RTLA` DSDT）；移除 `0x306F2` 并更新 `FIT`，保留 `MPDT` 与 `0x406F1 rev 0x0B000038`
- ReBAR：移植同系 `F8DV311` 原生 `PciBus`（`Setup` `0x7E → 0x7D`，33 处读取重定位并绑至 `Setup[0x48] Above 4G Decoding`，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（916 字形）+ `A134C001` v5 & `F8dv2MpAll` 双路全动态鸡血（`IntelSetup=0x17CB`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR + `PpmInitialize` 3 补丁）+ 解锁 `0x03F0`/`0x007D`/`0x007E`/`0x0381` 并补回 `Form 0x0081` 时序菜单（`$SPF` 同步 2,114 处偏移）+ 四重默认同步（保留 `Setup[0x73] Lan Wake up Control = Enabled`、关闭 DMI ASPM/RP L1 Substates/C3/C6，含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

</details>

<!-- Release 下载链接 -->
[V3R-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3R-ReBAR-Native/TFZH_V3R_8M.bin
[V3R-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3R-ReBAR-Native/TFZH_V3R.ROM
[V3R-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3R-ReBAR-Native/X99-TF-V3R-flash-kit.zip
[T8-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V6.0/T8ZH_V60_8M.bin
[T8-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V6.0/T8ZH_V60.ROM
[T8-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V6.0/X99-T8-V60-flash-kit.zip
[TF60-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V6.0/TFZH_V60_8M.bin
[TF60-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V6.0/TFZH_V60.ROM
[TF60-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V6.0/X99-TF-V60-flash-kit.zip
[AD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V4.4/AD3ZH_8M.bin
[AD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V4.4/AD3ZH.ROM
[AD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V4.4/X99-AD3-flash-kit.zip
[XD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD3-V2.11/XD3ZH_8M.bin
[XD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD3-V2.11/XD3ZH.ROM
[XD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD3-V2.11/X99-XD3-flash-kit.zip
[2D3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.02/2D3ZH_8M.bin
[2D3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.02/2D3ZH.ROM
[2D3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.02/X99-2D3-flash-kit.zip
[DD31-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD31-V1.1/DD31ZH_8M.bin
[DD31-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD31-V1.1/DD31ZH.ROM
[DD31-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD31-V1.1/X99-DD31-flash-kit.zip
[DD41-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD41-V1.0/DD41ZH_8M.bin
[DD41-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD41-V1.0/DD41ZH.ROM
[DD41-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD41-V1.0/X99-DD41-flash-kit.zip
[PF7-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-PF7-2021.06/PF7ZH_8M.bin
[PF7-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-PF7-2021.06/PF7ZH.ROM
[PF7-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-PF7-2021.06/X99-PF7-flash-kit.zip
[X99M-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V5.X/X99MZH_8M.bin
[X99M-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V5.X/X99MZH.ROM
[X99M-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V5.X/X99M-PLUS-D4-flash-kit.zip
[X99MD3-V40-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.0/X99MD3ZH_V40_8M.bin
[X99MD3-V40-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.0/X99MD3ZH_V40.ROM
[X99MD3-V40-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.0/X99M-PLUS-D3-V4.0-flash-kit.zip
[X99MD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.1/X99MD3ZH_8M.bin
[X99MD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.1/X99MD3ZH.ROM
[X99MD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.1/X99M-PLUS-D3-flash-kit.zip
[8D3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8D3-2.5G/8D3ZH_8M.bin
[8D3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8D3-2.5G/8D3ZH.ROM
[8D3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8D3-2.5G/X99-8D3-2.5G-flash-kit.zip
[TID3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TI-D3-PLUS/TID3ZH_8M.bin
[TID3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TI-D3-PLUS/TID3ZH.ROM
[TID3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TI-D3-PLUS/X99-TI-D3-PLUS-flash-kit.zip
[MGD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D3-ARGB/MGD3ZH_8M.bin
[MGD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D3-ARGB/MGD3ZH.ROM
[MGD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D3-ARGB/X99M-GAMING-D3-ARGB-flash-kit.zip
[D4M4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D4M4-V1.13/D4M4ZH_8M.bin
[D4M4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D4M4-V1.13/D4M4ZH.ROM
[D4M4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D4M4-V1.13/X99-D4M4-flash-kit.zip
[EV3V123-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.23/EV3V123ZH_8M.bin
[EV3V123-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.23/EV3V123ZH.ROM
[EV3V123-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.23/X99-EV3-V1.23-flash-kit.zip
[EV3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.51/EV3ZH_8M.bin
[EV3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.51/EV3ZH.ROM
[EV3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.51/X99-EV3-flash-kit.zip
[BD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD3/BD3ZH_8M.bin
[BD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD3/BD3ZH.ROM
[BD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD3/X99-BD3-flash-kit.zip
[QD4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V1.0/QD4ZH_8M.bin
[QD4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V1.0/QD4ZH.ROM
[QD4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V1.0/X99-QD4-flash-kit.zip
[P8D3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P8D3/P8D3ZH_8M.bin
[P8D3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P8D3/P8D3ZH.ROM
[P8D3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P8D3/X99-P8D3-flash-kit.zip
[D3M4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D3M4/D3M4ZH_8M.bin
[D3M4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D3M4/D3M4ZH.ROM
[D3M4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D3M4/X99-D3M4-flash-kit.zip
[JS8D3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-8D3/JS8D3ZH_8M.bin
[JS8D3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-8D3/JS8D3ZH.ROM
[JS8D3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-8D3/Jingsha-X99-8D3-flash-kit.zip
[D8I-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D8I-PLUS/D8IZH_8M.bin
[D8I-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D8I-PLUS/D8IZH.ROM
[D8I-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D8I-PLUS/X99-D8I-PLUS-flash-kit.zip
[F8V50-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8-V5.0/F8ZH_V50_8M.bin
[F8V50-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8-V5.0/F8ZH_V50.ROM
[F8V50-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8-V5.0/X99-F8-V5.0-flash-kit.zip
[KBUD4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D4/KBUD4ZH_8M.bin
[KBUD4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D4/Kingbox-X99-Ultra-D4-flash-kit.zip
[KBD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D3/KBD3ZH_8M.bin
[KBD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D3/Kingbox-X99-Ultra-D3-flash-kit.zip
[X99ED3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Soyo-X99E-D3/X99ED3ZH_8M.bin
[X99ED3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Soyo-X99E-D3/X99ED3ZH.ROM
[X99ED3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Soyo-X99E-D3/Soyo-X99E-D3-flash-kit.zip
[CD4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CD4-GAMING/CD4ZH_8M.bin
[CD4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CD4-GAMING/CD4ZH.ROM
[CD4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CD4-GAMING/X99-CD4-GAMING-flash-kit.zip
[AD3V3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V3.0/AD3V3ZH_8M.bin
[AD3V3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V3.0/AD3V3ZH.ROM
[AD3V3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V3.0/X99-AD3-V3.0-flash-kit.zip
[MD4V41-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/MD4V41ZH_8M.bin
[MD4V41-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/MD4V41ZH.ROM
[MD4V41-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/X99M-PLUS-D4-V4.1-flash-kit.zip
[AXP3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V5.23/AXP3ZH_8M.bin
[AXP3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V5.23/AXP3ZH.ROM
[AXP3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V5.23/X99-P3-V5.23-flash-kit.zip
[AXDM3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-DM3-V3.2/AXDM3ZH_8M.bin
[AXDM3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-DM3-V3.2/AXDM3ZH.ROM
[AXDM3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-DM3-V3.2/X99M-DM3-V3.2-flash-kit.zip
[K9D4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-K9/K9D4ZH_8M.bin
[K9D4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-K9/K9D4ZH.ROM
[K9D4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-K9/Juxieshi-X99-K9-flash-kit.zip
[FX9D4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-F-X9D-D4/FX9D4ZH_8M.bin
[FX9D4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-F-X9D-D4/FX9D4ZH.ROM
[FX9D4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-F-X9D-D4/Juxieshi-F-X9D-D4-flash-kit.zip
[D3MAX-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99-D3MAX/D3MAXZH_8M.bin
[D3MAX-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99-D3MAX/D3MAXZH.ROM
[D3MAX-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99-D3MAX/Aigo-X99-D3MAX-flash-kit.zip
[T8V20-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V2.0/T8V20ZH_8M.bin
[T8V20-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V2.0/T8V20ZH.ROM
[T8V20-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V2.0/X99-T8-V2.0-flash-kit.zip
[MGD4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4/MGD4ZH_8M.bin
[MGD4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4/MGD4ZH.ROM
[MGD4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4/X99M-GAMING-D4-flash-kit.zip
[MHD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-H-D3/MHD3ZH_8M.bin
[MHD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-H-D3/MHD3ZH.ROM
[MHD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-H-D3/X99M-H-D3-flash-kit.zip
[JSV10-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-V1.0/JSV10ZH_8M.bin
[JSV10-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-V1.0/JSV10ZH.ROM
[JSV10-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-V1.0/Jingsha-X99-V1.0-flash-kit.zip
[A3V12-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Angxun-X99-A3-V1.2/A3V12ZH_8M.bin
[A3V12-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Angxun-X99-A3-V1.2/A3V12ZH.ROM
[A3V12-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Angxun-X99-A3-V1.2/Angxun-X99-A3-V1.2-flash-kit.zip
[ZXD3V2-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0/ZXD3V2ZH_8M.bin
[ZXD3V2-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0/ZXD3V2ZH.ROM
[ZXD3V2-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0/Koenao-ZX-X99D3-V2.0-flash-kit.zip
[XD3201-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0-X99D3201/XD3201ZH_8M.bin
[XD3201-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0-X99D3201/XD3201ZH.ROM
[XD3201-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0-X99D3201/Koenao-ZX-X99D3-V2.0-X99D3201-flash-kit.zip
[EV3V2-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99-EV3-V2.0/EV3V2ZH_8M.bin
[EV3V2-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99-EV3-V2.0/EV3V2ZH.ROM
[EV3V2-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99-EV3-V2.0/Koenao-X99-EV3-V2.0-flash-kit.zip
[F8DV2-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Huananzhi-X99-F8D-V2.0/F8DV2ZH_8M.bin
[F8DV2-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Huananzhi-X99-F8D-V2.0/F8DV2ZH.ROM
[F8DV2-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Huananzhi-X99-F8D-V2.0/Huananzhi-X99-F8D-V2.0-flash-kit.zip

---

### ⚠️ 注意事项与风险提示

> [!CAUTION]
> **1. 全系 X99 主板批次与硬件核对红线（严禁盲目混刷）**
> 国产 X99 主板同一型号在不同出厂批次间，常存在供电 PWM、Super-I/O、网卡、芯片组（C612 / X99 / B85 / H81 / Q87）或内存规格（DDR3 / DDR4）换料差异。**刷写前请务必逐项核对：主板 PCB 丝印型号与版本号、内存类型（DDR3 / DDR4）、单/双路规格，以及原机 `$FID` / BIOS 日期**，严禁仅凭商品标题跨型号或跨批次混刷：
> - **同型号不同硬件批次不可互刷**：如华南 `X99-TF`（`V1/V2/V3` 同代通常兼容，但严禁与 `V6.0` 互刷）、`X99-T8`（`V2.0` 与 `V6.0` 严禁互刷）、`X99-AD3`（10 相 `V1/V2` 与 6 相 `V3.0` 专用版严禁互刷）；科脑 `X99-EV3`（`V1.23` / `V1.51` / `V2.0` 基底不同）与 `ZX-X99D3 V2.0`（区分 `X99D3201` 等不同底包）；精粤 `X99M-PLUS` 需严格区分 `D3 / D4` 及 `V3.1-V4.0 / V4.1-V4.2 / V5.X` 批次。
> - **共 `$FID` 不同主板严禁混刷**：部分同厂主板共用 `$FID`（如 `G3X99916` 对应 `F8 V5.0 / T8 V2.0 / TF V3.0`；`HN368001` 对应 `T8 V6.0 / TF V6.0`；`X9MP2009` 对应精粤 `X99M-PLUS D3 V4.1 / D4 V4.1`），请务必以 **PCB 丝印型号** 与对应主板目录说明为准。
>
> **2. 刷写与备份规范**
> - 刷写第三方 BIOS 存在风险，**刷前务必完整备份原厂固件**；标注为 `⚠️ 未实机测试` 的型号强烈建议自备 CH341A 等 SPI 编程器。
> - **所有型号均强烈推荐优先运行对应目录下的 `*_BIOS_ONLY.bat` 仅刷写 8 MB BIOS 区**（不动原机 IFD / Intel ME / MAC，自带只读环境体检、8 MB 分区拦截与 SHA-256 回读校验）；刷完跨版本升级后建议断电清 CMOS 或进 BIOS 加载优化默认值并保存重启。
>
> **3. v5.1 功耗墙默认策略与供电安全警告**
> - `v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数，上限 `300W / 350W`）和拉长时间窗口（`PL1 Tau`，如 `56s`）**；但供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板严禁盲目拉高功耗、拉长时间或关闭 SVID 长时间烤机，否则有烧供电风险（风冷或老旧/入门主板建议保持默认 `Auto` / `1s` 窗口与 `SVID = 启用`，或手动限低功耗）。

### 🖥️ 显卡 Resizable BAR 与纯 UEFI（默认关闭 CSM）兼容性说明

> **版本选择建议**：
> - **显卡确认支持 UEFI GOP（且系统为 GPT 纯 UEFI 引导）**：可直接刷入**默认主版本**（开箱即开启纯 UEFI + 原生 ReBAR + 优化甜点设置）；
> - **显卡不支持 UEFI GOP（如老卡/矿卡）、系统为 MBR 传统引导，或不确定自己显卡/系统是否支持**：**优先刷入“保持原厂默认设置”的 `_DEF` 伴随版本**（`*_DEF.ROM` / `*_DEF_8M.bin`，保留原厂 CSM 等出厂默认配置），确保安全亮机进 BIOS 后再按需自行修改各项设置。

如遇 **开机黑屏** 或 **GPU-Z 显示 ReBAR 关闭**，请先按以下两张表排查显卡与系统条件，**切勿误判为主板 BIOS 未生效**：

#### 1. 哪些显卡不支持 Resizable BAR？

> **硬性前提**：Resizable BAR 必须同时满足 **`CSM = 禁用`** + **`大于 4G 地址解码 = 启用`** + **GPT 分区纯 UEFI 引导** + **显卡硬件与 VBIOS 支持**。**只要在 BIOS 中手动打开了 CSM，GPU-Z 就必然显示 `Resizable BAR: Disabled`**（点开 GPU-Z 的 `Resizable BAR` 按钮可查看具体哪一项为 `No`）。

| 品牌 | 典型型号与说明 | 支持情况 |
| :--- | :--- | :--- |
| **NVIDIA** | **RTX 20 系及更老全系**（Turing `RTX 20xx / GTX 16xx`、Pascal `GTX 10xx`、Maxwell `GTX 9xx` 等）；**矿卡 / 计算卡**（如 **CMP 30HX / 40HX / 50HX**、`P106 / P104 / P102`、`Tesla P40 / M40` 等）——此类显卡 VBIOS 本身无 ReBAR 能力，GPU-Z 会提示 BIOS/VBIOS 不支持，属显卡自身限制 | ❌ 不支持 |
| **NVIDIA** | **RTX 30 系首发早期批次**（如部分早期 RTX 3060 Ti / 3070 / 3080 / 3090）需先刷卡厂官方新版支持 ReBAR 的 VBIOS；**RTX 3060 / 40 / 50 系**出厂原生支持 | ⚠️ 需升级 VBIOS |
| **AMD** | **RX 6000 / 7000 / 9000 系（RDNA 2+）** 原生完整支持；**RX 5000 系（RDNA 1）** 需较新驱动与 VBIOS | ✅ 原生支持 |
| **AMD** | **RX 400 / 500 系（Polaris，如 RX 580）与 Vega** 依赖具体卡厂 VBIOS（部分原厂卡可开，大量矿卡改版 VBIOS 不支持）；**R9 300 / HD 7000 及更老架构**不支持 | ⚠️ 视卡而定 / 不支持 |
| **Intel** | **Arc A / B 系列（锐炫独显）** 原生支持且高度依赖 ReBAR，开启后性能提升显著 | ✅ 强烈推荐开启 |

#### 2. 哪些显卡 / 环境在纯 UEFI（关闭 CSM）下容易开机黑屏？

| 常见类型 | 典型例子 | 现象与原因 | 处理建议 |
| :--- | :--- | :--- | :--- |
| **无 UEFI GOP 的老显卡** | GTX 600 / 早期 GTX 700（如 GTX 650/660/760）、早期 HD 7000 / R7 / R9 | 仅含传统 Legacy VBIOS，关闭 CSM 后无 UEFI 显示输出 | 直接改刷 **`_DEF` 伴随版本**（保持原厂默认设置），或在主版本中开启 `CSM 兼容支持`（必要时关闭 `大于 4G 地址解码`）；也可给显卡刷入带 GOP 的 VBIOS |
| **矿卡 / 魔改 VBIOS 卡** | **CMP 30HX / 40HX / 50HX**、`P106 / P104`、刷过挖矿/魔改 VBIOS 的 RX 470/570/580/590 或魔改显存卡 | VBIOS 缺少、精简或损坏了 UEFI GOP 模块（部分矿卡本身无显示输出接口） | 直接改刷 **`_DEF` 伴随版本**，或在主版本中手动开启 `CSM 兼容支持` 亮机，或搭配一张支持 UEFI GOP 的亮机卡；注意开启 CSM 后 ReBAR 会自动关闭 |
| **双卡混插（亮机卡 + 算力卡）** | **AMD 亮机卡 + CMP 40HX / P104 等无头算力卡** | 若算力卡插在第一条主 PCIe x16 槽（优先初始化），纯 UEFI 关 CSM 下常找不到有效 GOP 输出导致黑屏；即使亮机，在 GPU-Z 中也表现为 **AMD 亮机卡 ReBAR 正常开启、40HX 提示 BIOS 原因关闭** | **将带 UEFI GOP 的 AMD/N 卡亮机卡插在第一条主 PCIe x16 槽，40HX 等算力卡插副槽**；仅单卡环境或副卡本身兼容时保持 CSM 禁用即可；40HX 提示 BIOS 原因属显卡自身 VBIOS 不支持 ReBAR，非主板故障 |
| **DP 固件老旧的 N 卡** | GTX 700 / 900 / 10 系（Maxwell / Pascal）及极少数早期 20 系，使用 **DP 1.3/1.4 线** | 关 CSM 下 DP 口黑屏（看不到 BIOS Logo），但 **HDMI 口正常** | 先改插 **HDMI 线** 进系统，运行 NVIDIA 官方 `DisplayPort Firmware Update Tool` 升级显卡 DP 固件即可恢复 DP 亮机 |
| **MBR 传统分区系统盘** | 旧机迁移过来的 Legacy + MBR 分区 Windows 系统 | 关 CSM 后找不到 UEFI 启动项，直接进 BIOS 或黑屏无引导 | 可直接刷入 **`_DEF` 伴随版本** 保持原厂引导兼容性；或先开启 CSM 进系统，使用 Windows 自带 `mbr2gpt` 无损转为 GPT 分区后再关闭 CSM |

> **提示**：总结而言，**确认支持 UEFI 的显卡可刷默认主版本；不支持 UEFI 或不了解自身硬件/系统情况的玩家，优先刷入“保持原厂默认设置”的 `_DEF` 伴随版本（`*_DEF.ROM` / `*_DEF_8M.bin`）后再自行修改设置**。若已刷主版本遇到黑屏，请优先尝试 **更换 HDMI 线**（或双卡将 GOP 亮机卡插到首槽），或在可亮机状态下进 BIOS 手动开启 `CSM 兼容支持`。

---

<a id="power-limit-deep-dive"></a>

## ⚡ 深度原理：E5 熔丝功耗墙、动态北桥与社区“一键鸡血”对比

不少用户在接触 X99 魔改固件时会有一个疑问：既然 E5-2600 v3/v4 的 TDP 写死在 CPU 熔丝里，单纯拉高 BIOS 功耗墙并不能直接突破上限，那国内社区流行的“一键鸡血”、各类“功耗欺骗”以及常说的“动态鸡血”究竟是怎么工作的？与 **SnowMod-X99BIOS** 的方案又有哪些区别？

### 1. 底层原理：为什么只拉高 `PL1 / PL2` 破不了熔丝墙？

Haswell-EP（E5 v3）和 Broadwell-EP（E5 v4）采用**片内集成调压器（FIVR）**架构。主板 VRM 提供单一主输入电压 `VCCIN`（约 1.8V–1.9V），并通过检流电路将输入电流汇总为 `IMON` 信号，经由 **SVID** 总线实时汇报给 CPU 内部的电源控制单元（PCU）。PCU 算出封装功耗后，会同时对照两道上限：

- **软上限**：BIOS 或系统写入 `MSR 0x610`（及 MMIO / PCU CSR）的 `PL1 / PL2`。
- **硬上限**：出厂烧死在 CPU 硅片熔丝里的 **Fused TDP**（例如 E5-2696 v3 为 145W）。

对于锁频的 E5-2600 v3/v4，PCU 在稳态负载下遵循软硬取严原则。单纯在 BIOS 里把 `PL1 / PL2` 拉到 `220W / 250W` 甚至 `4095W`，只能解除主板原厂 BIOS 较保守的软墙，无法直接突破 CPU 熔丝硬墙；一旦跑 AVX2 或 FPU 满载，真实功耗撞上熔丝 TDP，CPU 依然会降频。

### 2. 国内社区最流行的“一键鸡血”是怎么做的？

国内贴吧、B 站和各类工具箱里流传的“一键鸡血”，大幅降低了 E5 v3 解锁全核睿频的上手门槛。它的底层做法通常是把 **“解锁全核睿频 + 固定降压 + CPU 侧功耗欺骗”** 打包进同一套流程：

1. **移除微码暴露接口**：删除 BIOS 里的 `06F2` 微码（并在 Windows 下屏蔽 `mcupdate_GenuineIntel.dll`），使 Haswell-EP 保留未封堵的 OC Mailbox（`MSR 0x150`）接口（该接口的电压控制机制详见 [Plundervolt 论文](https://plundervolt.com/doc/plundervolt.pdf)）。
2. **注入固定降压驱动**：注入预编译、参数预设好的 PEI 或 DXE 驱动（早期常见写死 `-50mV/-70mV` 的现成 `.ffs`，后来演进为用 [S3TurboTool](https://miyconst.github.io/hardware/cpu/intel/2023/11/18/tbu-s3turbotool.html) 替换 `PchS3Peim` 或追加 DXE 驱动，或通过 [Mi899](https://github.com/miyconst/Mi899) 刷入预制鸡血 BIOS）。
3. **配合开启 CPU 侧 SVID/FIVR 功耗欺骗**：即 [freecableguy/v3x4](https://github.com/freecableguy/v3x4) 中的 `PowerCut`，在 [S3TurboTool 文档](https://github.com/Koshak1013/HuananzhiX99_BIOS_mods/blob/master/README.md) 中常被称为 `SVID/FIVR bug`。其原理是禁用 CPU 的动态 SVID 遥测，让 PCU 读不到真实高功耗，从而绕过熔丝 TDP 触发的降频；部分早期偏激进的版本（如 [v3x4 Releases 中的 `pc1.9v` 变体](https://github.com/freecableguy/v3x4/releases)）还会同时启用固定 `1.90V` 的 `VCCIN`。

至于社区偶尔提到的另外两种“功耗欺骗”：通过 BIOS 改写主板 PWM 的 **IMON 斜率/偏移量**，主要适用于采用可编程数字 PWM 的大厂主板，在国产 X99 主板（PWM 型号较杂且不同批次可能换料）上较难做通用适配；而直接动烙铁改主板检流电阻的硬改方案，在普通玩家社区里几乎很少见。

### 3. 顺带厘清：社区常说的“动态鸡血”到底指什么？

中文 X99 社区里常说的“动态鸡血”，绝大多数时候核心指的是**动态北桥（Dynamic Uncore / Ring）**，即对 `MSR 0x620`（`MSR_UNCORE_RATIO_LIMIT`）的不同处理方式：

- **早期定频北桥（Static Uncore）**：写 `MSR 0x620` 时把 Uncore 的 `Min Ratio` 和 `Max Ratio` 一起锁死在最大值（如 `0x1E1E`）。优点是内存与 L3 延迟最低，但待机功耗偏高；且满载时北桥会与核心争抢 Package TDP，反而容易把核心全核睿频顶下来。
- **动态北桥（Dynamic Uncore）**：保留 `Min` 在 `12x`（`0x0C` / 1.2GHz）附近、只把 `Max` 拉高，让北桥频率随负载动态升降——轻载/待机时回落到 1.2GHz 附近显著降低功耗与发热；重载/烤机时不死磕最高北桥频，给核心让出更多功耗墙余量，往往能让全核睿频稳得更高。

由于社区叫法并不完全统一，“动态鸡血”有时也会顺带涵盖另外两层含义：**保留 EIST / C-States 的动态变频**（待机能降频、满载全核拉满，区别于定频锁核）以及 **Offset 动态降压**（保留 PCU 调压曲线并施加负向偏移，区别于定压 Override）。**SnowMod-X99BIOS 的“全动态”默认同时兼顾这三层机制**，并在本仓库文档与方案说明中明确区分标注为 `动态北桥 (Dynamic Uncore)` 与 `Offset 动态负压`。

### 4. 传统“一键鸡血”的不便之处与 SnowMod-X99BIOS 的改进

从底层破墙机制来看，SnowMod-X99BIOS 的 `A134C001.efi` 同样基于 Haswell-EP 的 `MSR 0x150` 接口，但传统一键鸡血在日常使用和多板维护上有几个比较明显的不便之处，这也是本方案重构交互和架构的原因：

- **降压参数固化在驱动里，微调与容错不太方便**
  传统方案多把降压幅度和驱动一起打包写死，遇到体质偏紧的 CPU 时，若预设降压过低导致不开机或蓝屏，无法在 BIOS 里直接回调，往往需要重新打包刷写甚至借助编程器恢复。本方案将 **IA（核心）、CLR（缓存/环形总线）、SA（系统代理）三路 Offset 负压（5–110 mV）** 全部开放到双语 IFR 菜单中，先通过降压从物理上降低真实功耗与发热（$P \propto C \cdot V^2 \cdot f$），调得过激时清 CMOS 即可恢复。
- **各项机制打包在一起，缺少独立控制与状态区分**
  不少二次流转的成品鸡血包并未标明内部参数细节（如是否锁死定频北桥、是否启用固定高压 `VCCIN`），用户较难预判待机功耗表现，也容易遇到 S3 睡眠唤醒后状态不一致的问题（连 [ThrottleStop](https://www.techpowerup.com/download/techpowerup-throttlestop/?version=7.4) 也专门为此加入了唤醒后自动重开 PowerCut 的机制）。本方案将 **动态北桥（Dynamic Uncore）+ 三路 Offset 降压（治本）+ IFR 可配 `PL1 / PL2` 与 PCU CSR `0x0A0040E8/EC` 功耗墙同步（兼容 E5-1600 v3）+ Haswell-EP `PowerCut`（`MSR 0x150` `0x80000013`）** 清晰分层，并在已验证主板与众测主板间做好驱动版本隔离，兼顾多款国产主板的通用性与稳定性。
- **单点解锁之外，平台级体验仍需自行补齐**
  传统一键工具主要聚焦删微码与注入鸡血驱动，而本方案在同一套固件中一并整合了中英对照批注菜单、原生 ReBAR、IIO MMIO 大显存资源分配，以及刷写前的强制备份与校验流程，减少反复拆包拼凑的成本。

### 5. 方案横向对比

| 维度 | SnowMod-X99BIOS（本方案） | 社区主流“一键鸡血”包 | 大厂 BIOS 改 IMON 欺骗 |
| :--- | :--- | :--- | :--- |
| **核心原理** | 动态北桥 + 三路 Offset 负压 + 可配软墙 + CPU 侧 `PowerCut` | 删微码 + 固定降压驱动 + SVID/FIVR 欺骗 | 改写数字 PWM 的 IMON 斜率 / 偏移 |
| **北桥策略** | **默认动态北桥（Dynamic Uncore，`MSR 0x620`）** | 视具体驱动而定（部分早期包锁死定频北桥） | 不涉及北桥策略 |
| **E5 v3 表现** | 全核满血 + FPU 不降频，待机与满载发热更低 | 可全核满血，参数固定 | 有效（仅限支持的数字 PWM） |
| **E5 v4 表现** | 无法破熔丝墙（OC Mailbox 已封死） | 无法破熔丝墙 | **有效**（依赖特定大厂主板） |
| **国产 X99 通用性** | **极高**（纯 CPU 寄存器，不挑 PWM） | 高（但驱动版本与参数组合较杂） | **极低**（寨板 PWM 杂且常换料） |
| **可调性与容错** | **BIOS IFR 实时可调，清 CMOS 即恢复** | 参数写死在驱动内，不稳需重刷或用编程器 | 依赖隐藏菜单，设错易不开机 |
| **功耗读数与保护** | 开 `PowerCut` 后读数失真；不破坏硬件 OCP | 含 `PowerCut` 时读数失真；固定 `VCCIN` 待机功耗偏高 | 读数按比例缩水；保留硬件 OCP |

> [!CAUTION]
> **⚡ 供电与散热安全警告（v5.1 必读）**
> 1. **`PL1 时间窗口 (Tau)` 与 `SVID` 烤机烧供电风险**：`v5.1` 修复 `长期功耗时间窗口` 后，手动拉长 PL1 时间（例如设为 `56s`）可让 FPU / AVX2 满载频率显著提高、整包功耗大幅飙升（如 E5-2696 v3 单烤 FPU 可达 ~237W 且升温极快）。**供电散热较弱、机箱无风道直吹供电或 MOS 管已老化的 X99 主板，严禁盲目拉长 PL1 时间窗口或关闭 SVID 通信长时间满载烤机，否则存在烧毁主板供电（MOS / 电感）的风险！**
> 2. **安全建议**：普通风冷或老旧/入门 X99 主板建议**保持默认 `1s` 时间窗口与 `SVID = 启用`**（或手动将 `PL1 / PL2` 限制在更低瓦数），并在良好供电风道下配合负压降压循序渐进测试。
> 3. **关于 E5 v4（Broadwell-EP）与读数**：Intel 已在 v4 上从微码与硬件层面封死了 OC Mailbox 接口，**无论是本方案还是社区一键鸡血，都无法靠通用 BIOS 寄存器破解 v4 的熔丝功耗墙**；开启 `SVID 禁用 / PowerCut` 后 AIDA64 / HWiNFO 封装功耗读数会失真，此时**主板 VRM 的相数、MOS 规格与散热风道就是实际上的功耗上限**。

---
## ❤️ 支持项目 | Support This Project

如果本项目对您有所帮助，欢迎自愿支持项目的持续维护。赞助将用于固件研究、硬件测试、兼容性验证、中英对照文档完善及后续维护。

<p align="center">
  <a href="https://afdian.com/a/snow930"><img src="https://img.shields.io/badge/爱发电-Afdian-946CE6?style=for-the-badge" alt="爱发电"/></a>
</p>

### 微信支付 | WeChat Pay

<p align="center"><img src="assets/support/wechat.png" width="260" alt="微信支付赞助二维码"/></p>
<p align="center"><sub>扫码自愿支持项目 / Scan to support voluntarily</sub></p>

**所有 BIOS 文件及项目资源均免费开放。赞助完全自愿，不与下载权限、服务承诺或特殊权限绑定。**

详细支持方式：[docs/SUPPORT.md](docs/SUPPORT.md)。


## 📄 开源协议与免责声明

### 1. 开源协议与版权边界
* **本项目原创及修改部分**：本仓库中的自研/定制 EFI 驱动配置、IFR 菜单修改、中英对照与批注界面补丁、一键刷写批处理脚本（`*.bat`）及配套文档，均基于 **[MIT License](LICENSE)** 开源。
* **第三方与原厂组件**：各主板原厂固件基底（`bak/` 目录及 ROM 中的原厂模块）、Intel CPU 微码（Microcode）、Intel Management Engine（ME）固件、Intel Flash Programming Tool（FPT）及第三方开源工具（如 `ReBarDxe` 等）的版权归各自原厂及原作者所有，仅作技术研究、硬件兼容性修复与个人学习用途提供，不包含在本项目的 MIT 授权范围内。

### 2. 二次修改与引用规范
欢迎社区开发者、UP 主及折腾爱好者基于本项目进行二次修改、适配新主板或研究学习。根据 **MIT License** 要求，二改分发时请遵守以下约定：
1. **保留版权与协议**：在二改仓库或发布包的显眼位置（如 `README` 或 `LICENSE` 文件中）保留原仓库名称（**SnowMod-X99BIOS / Snow X99**）、原作者署名（**snow930**）及 MIT 许可声明。
2. **标注修改内容与出处**：若基于本项目的 SimSun 16px 点阵字库、IFR 菜单、一键刷写脚本或定制驱动进行二次开发并公开发布，请注明修改自本项目并附上原仓库链接：`https://github.com/snow930/SnowMod-X99BIOS`。
3. **非商用与防倒卖提示**：本项目免费开源初衷是服务广大 X99 玩家；若发现有人直接搬运本仓库固件用于闲鱼/淘宝等平台有偿代刷或倒卖，请玩家注意甄别，切勿上当。

### 3. 硬件风险与刷写免责声明
> ⚠️ **使用前请务必阅读以下风险提示：**
1. **刷写风险自担**：刷写第三方修改版 UEFI/BIOS 固件属于高风险底层操作。如因型号核对错误、硬件批次不符、供电异常、刷写过程断电或操作不当导致主板无法开机（“变砖”）、NVRAM/MAC 地址丢失或需使用编程器救砖，**所有后果及维修成本均由使用者自行承担**。
2. **超频与调压风险**：本系列固件开放了全动态睿频、功耗墙（PL1/PL2）解锁及核心/缓存/非核心（IA/CLR/SA）电压偏移调节功能。不当的功耗或电压设置可能导致系统不稳定、数据损坏甚至硬件永久性损伤，请在充分了解硬件规格与散热能力的前提下循序渐进调试。
3. **未实机测试版本提示**：标注为 `⚠️ 未实机测试` 的方案基于对应原厂固件构建，作者未在物理主板上完整验证，刷写前强烈建议自备 CH341A 等 SPI 编程器及原厂备份（`bak/`）。
4. **按原样提供（AS IS）**：本仓库所有固件、工具与文档均按“现状”提供，不附带任何明示或暗示的适销性、特定用途适用性或无故障担保。下载或使用本仓库内容即视为您已完全理解并同意上述条款。
