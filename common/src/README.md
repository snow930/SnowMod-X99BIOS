# SnowMod-X99BIOS 公共 DXE 驱动源码与单板清单中心 (`common/`)

本目录集中托管全仓库 45 款 X99 主板共用的 DXE 驱动源码与统一单板清单配置，配合 [`tools/`](../../tools/) 自动化构建与审计管线使用。

## 一、文件清单

| 文件 | 说明 |
|---|---|
| [`A134C001.c`](A134C001.c) | 集中参数化 `A134C001` v5-C 主引擎源码（支持全部 5 种 `IntelSetup` 偏移模板及自定义诊断变量名 `/DDIAG_VAR_NAME`；修复 `MSR 0x620` `[6:0]=MAX/[14:8]=MIN` 与 `MSR 0x610` 左移功耗编码） |
| [`X99MpAll.c`](X99MpAll.c) | 集中参数化双路 Socket 1 伴随同步驱动源码（覆盖 `Dd41MpAll`、`Js8d3MpAll`（含 `Jingsha-X99-8D3` 与单/双路兼容 `Jingsha-X99-V1.0`）、`F8dv2MpAll`、`J8d3MpAll`、`Dd31MpAll`） |
| [`SnowModBrandDxe.c`](SnowModBrandDxe.c) | 集中参数化 SMBIOS 品牌印记驱动（支持 `/DBRAND_*` 宏注入 Type 0 / Type 1 / Type 2 Version / Type 11） |
| [`chkstk.asm`](chkstk.asm) | 修正后的 x64 `__chkstk` 栈探测汇编（先比较后减防无符号下溢） |
| [`../boards.json`](../boards.json) | 全 45 款主板单一事实清单（记录 `$FID`、`IntelSetup`/`Setup` 偏移、ReBAR 路径、微码清理策略、`PpmInitialize` 策略、品牌字段、刷写前置校验规则） |

## 二、集中构建示例

直接通过 [`tools/board_pipeline.py`](../../tools/board_pipeline.py) 驱动编译、FFS 封装重定位、四重默认同步与全套静态校验：

```powershell
# 验证全部 45 款主板清单与镜像静态一致性
python tools/board_pipeline.py verify-all

# 为指定主板编译 DXE 驱动产物（输出至临时/构建目录或指定目录）
python tools/board_pipeline.py build-drivers --board Jingsha-X99-V1.0

# 刷新全部 45 款主板 FLASH_WINDOWS_*_BIOS_ONLY.bat 预检逻辑
python tools/board_pipeline.py gen-flash-scripts
```
