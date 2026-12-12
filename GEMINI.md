# X99 / UEFI BIOS Tools

本机 UEFI/BIOS 分析与提取工具目录位于 `G:\_x99_tools\bin`，包含以下可执行文件：
- `UEFIExtract_win64.exe` / `UEFIExtract_win32.exe`
- `UEFIFind_win64.exe` / `UEFIFind_win32.exe`
- `ifrextractor.exe`

在需要解析、提取或查找 UEFI/BIOS 固件镜像时，优先直接调用 `G:\_x99_tools\bin` 下的对应工具（默认优先使用 64 位版本）。

# 本机基准参考 BIOS

`g:\DOWNS\X99-BIOS\repo\Huananzhi-X99-TF-V3.0-ReBAR-Native` 是**本机实机在用的 BIOS**（含 `TFZH_V3R.ROM` / `TFZH_V3R_8M.bin` 等完整调试与实测产物），本机调试与验证最为方便。
在分析、移植、排查或对比其他主板固件时，**优先以 `Huananzhi-X99-TF-V3.0-ReBAR-Native` 作为首选参照基线进行对比**。

# README 主板一览表格规范

维护根目录 `README.md` 与 `README_EN.md` 的分品牌主板一览表时，必须遵循以下规范：

1. **统一使用 GitHub 兼容 HTML `<table>` 固定列宽**：所有品牌子表使用 `<th align="left" width="...">` 固定像素列宽（总宽 `880px`，适配 GitHub 桌面端正文宽度，不使用会被 GitHub 过滤的 `style="..."`）。
2. **标准列宽分配**：
   - `README.md`：`主板型号与说明（点击查看详情）` `380` ｜ `ReBAR 方案` `142` ｜ `验证状态` `166` ｜ `下载` `96` ｜ `反馈打卡` `96`
   - `README_EN.md`：`Motherboard &amp; Notes (click for details)` `370` ｜ `ReBAR` `132` ｜ `Status` `186` ｜ `Download` `96` ｜ `Feedback` `96`
3. **单行与文案约束**：
   - 右侧 4 列（`ReBAR 方案`、`验证状态`、`下载`、`反馈打卡`）尽量保持单行不换行（保证 `⚠️ 未实机测试` / `✅ 社区已实测` / `✅ 已实机验证` 单行显示）；
   - 反馈列不加 `↗` 箭头，统一使用 `打卡反馈` / `Check-in`；
   - 第 1 列（`主板型号与说明`）内容较长时允许自然双行显示。
4. **HTML 写法约束**：`<td>` 内统一使用标准 HTML 标签（`<strong>`、`<code>`、`<a href="...">`），URL 中的 `&` 转义为 `&amp;`，避免残留未解析的 Markdown 语法或 `[...][...]` 引用式链接。

# X99 魔改任务分工与 `dsh` 调用约束

1. **禁止主动 / 自动调用 `dsh`**：**仅当用户明确提出需要调用 `dsh` 时才调用 `dsh`**；未收到用户明确指令时，包括阶段 1–5.5（底层二进制改造）及阶段 6（词条翻译/校对）在内的所有任务，均直接在主会话中完成，**不要**主动或自动外包给 `dsh`（`cospan`）。
2. **阶段 1–5.5（底层二进制改造）主会话直出**：微码清理与 `FIT`/`MPDT` 维护、`A134C001` v5 + `PpmInitialize` 防覆写、`PciBus` 原生 ReBAR 反汇编重定位、IFR 菜单解锁与 `$SPF`/四重默认值同步、`SnowModBrandDxe` 与 `AMITSE` 顶底栏等结构性改造，直接在主会话中按成熟套路写脚本一次跑完（通常 10–15 分钟）。
3. **`dsh` 模型与推理档位约束**：仅在用户明确要求调用 `dsh` 时触发，且统一使用 **DeepSeek v4.1 + `--effort high`**，**禁止使用 `--effort max`**。

# Issue 故障排查与回复规范

1. **卡代码 / 无法开机场景禁止建议 Windows 刷写**：当用户反馈刷写后卡 POST 代码（如 `02`、`4F`、`b7`、`FF` 等）、黑屏或无法进系统时，**禁止**再建议其运行 Windows 批处理（`FLASH_WINDOWS_*.bat`）或 `fptw64` 刷写；应直接引导使用**编程器**整片写入修复后的 16 MB 完整 `.ROM`（现代显卡用甜点版，无 GOP 老卡用 `_DEF.ROM`）或写回原机备份，并提醒核对新版 MD5 及刷后断电清 CMOS。
2. **面向用户的故障说明优先用白话**：回复 Issue 解释固件问题或修复原因时，用通俗易懂的语言说清楚卡在哪个开机阶段、问题出在哪里以及接下来的具体操作，避免堆砌生硬术语。

# Skill 更新自动同步与 GitHub 推送规范

每当更新 `C:\Users\WIN11\.gemini\config\skills\x99-bios-mod` 或本项目 `GEMINI.md` 后，**必须自动执行以下同步与推送流程**（无需等待用户再次催促）：
1. 将 `C:\Users\WIN11\.gemini\config\skills\x99-bios-mod\` 的改动（排除 `__pycache__`）及 `g:\DOWNS\X99-BIOS\repo\GEMINI.md` 同步到 `g:\DOWNS\X99-BIOS\repo\x99-bios--skills\`；
2. 在 `g:\DOWNS\X99-BIOS\repo\x99-bios--skills` 内核对 `git status` / `git diff`（避免无意义的纯行尾噪声），提交清晰 commit 并 `git push origin main` 推送至 `https://github.com/snow930/x99-bios--skills.git`。
