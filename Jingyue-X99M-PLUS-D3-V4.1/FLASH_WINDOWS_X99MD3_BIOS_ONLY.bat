@echo off
setlocal
set "FLASH_BAT=%~f0"
title JGINYUE X99M-PLUS D3 V4.1 - Flash Modded BIOS Region 8MB
fltmc >nul 2>&1
if errorlevel 1 (
    powershell -NoProfile -Command "Start-Process -FilePath $env:FLASH_BAT -Verb RunAs"
    exit /b
)
powershell -NoProfile -ExecutionPolicy Bypass -Command "$t=[IO.File]::ReadAllText($env:FLASH_BAT,[Text.Encoding]::UTF8); $m='#==='+'PS==='; $i=$t.IndexOf($m); & ([scriptblock]::Create($t.Substring($i+$m.Length))) $env:FLASH_BAT"
exit /b %errorlevel%
#===PS===
param([string]$BatPath)
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
[Console]::InputEncoding  = [System.Text.Encoding]::UTF8
$WorkDir = Split-Path -Parent $BatPath
Set-Location -LiteralPath $WorkDir
Clear-Host

function Wait-KeyExit {
    param([int]$Code = 0)
    Write-Host ''
    Write-Host '已结束 / Finished. 按任意键关闭窗口...' -ForegroundColor Gray
    try {
        if (-not [Console]::IsInputRedirected) {
            $null = $Host.UI.RawUI.ReadKey('NoEcho,IncludeKeyDown')
        }
    } catch {}
    exit $Code
}

$BannerLines = @(
    '精粤 JGINYUE X99M-PLUS D3 V4.1/V4.2 (X9MP2009) - 刷写魔改 8MB BIOS 区（推荐）'
    'JGINYUE X99M-PLUS D3 V4.1/V4.2 (X9MP2009) - Flash Modded BIOS Region 8MB'
    '镜像 Image: X99MD3ZH_8M.bin / X99MD3ZH_DEF_8M.bin  保留原厂 IFD 与 ME'
)
$Variants = @(
    @{ Key = '1'; Label = '[1] 甜点默认版 / Sweet-spot Defaults (X99MD3ZH_8M.bin)'; Desc = @('默认关闭 CSM、开启 Above 4G/ReBAR 及鸡血/C-State/ASPM 调优（现代 UEFI 显卡推荐）'); Img = 'X99MD3ZH_8M.bin' }
    @{ Key = '2'; Label = '[2] 原版默认版 / Stock Defaults      (X99MD3ZH_DEF_8M.bin)'; Desc = @('保持原厂默认设置（老显卡/无 GOP 兼容防黑屏，保留全部魔改功能与菜单解锁）'); Img = 'X99MD3ZH_DEF_8M.bin' }
)
$MenuPrompt = '请输入选项编号 [1/2] (其他键退出): '
$NoticeLines = @(
    '[重要兼容性提示 / Compatibility Notice]'
    '  1. 本固件基于精粤官网 2024-07-03 版 X99M PLUS D3(V4.1) 套件原厂底包定制'
    '     Built for JGINYUE X99M-PLUS D3 V4.1/V4.2 (16MB SPI Flash).'
    '  2. 仅覆盖 8MB BIOS 区域，完全不动主板原厂 IFD 与 ME'
    '     Only overwrites 8MB BIOS region; keeps stock IFD and ME intact.'
    '  3. 刷写期间切勿断电或重启，建议接入稳定电源或 UPS'
    '     Do NOT power off or reboot during flashing. Use a UPS if possible.'
)
$AckPrompt = '确认主板为精粤 X99M-PLUS D3 V4.1/V4.2 并继续? 输入 Y 确认，其他键退出 [Y/N]: '
$DoneLines = @(
    '刷写与回读校验全部完成'
    '请重启并清 CMOS，或在 BIOS 中按 F3 加载优化默认值再按 F4 保存'
    '本版已移植原生 PciBus Resizable BAR，清 CMOS 后无需运行 ReBarState.exe'
)
$BackupFile = 'BACKUP_BIOS_PRE_X99MD3.BIN'
$InitialBackupFile = 'BACKUP_INITIAL_BIOS_8M.BIN'
$ExpectedSize = 8388608
$VerifyTmp = 'VERIFY_TMP_8M.BIN'
$FptRegionArg = '-bios'
$ShowErr280Hint = $false

# ---------- Banner ----------
$Sep = '===================================================================='
Write-Host $Sep -ForegroundColor Cyan
for ($idx = 0; $idx -lt $BannerLines.Count; $idx++) {
    $line = $BannerLines[$idx]
    if ($idx -eq 0) {
        Write-Host ('  ' + $line) -ForegroundColor White
    } elseif ($line -match 'Image:|镜像') {
        Write-Host ('  ' + $line) -ForegroundColor DarkCyan
    } else {
        Write-Host ('  ' + $line) -ForegroundColor Gray
    }
}
Write-Host $Sep -ForegroundColor Cyan

# ---------- Read-Only Environment & Hardware Pre-Check ----------
$BoardPrecheck = @{
    Board                = 'Jingyue-X99M-PLUS-D3-V4.1'
    Fid                  = 'X9MP2009'
    SharedFidSiblings    = @('Jingyue-X99M-PLUS-D4-V4.1')
    ExpectedMemory       = 'DDR3'
    ExpectedSockets      = 1
    ExpectedProductRegex = 'X99M-PLUS D3|X99MD3'
    DangerProductRegex   = 'X99M-PLUS D4|X99MD4|^X99M$'
    DangerVersionRegex   = 'MD4|V5\.'
    DangerBiosDate       = ''
    PcbCheckNote         = 'X9MP2009 为精粤 X99M-PLUS D3 V4.1 与 D4 V4.1 共用 $FID！本固件仅限 DDR3 内存插槽的 D3 V4.1/V4.2，切勿刷入 D4 版！'
}

Write-Host '[只读环境体检与智能推荐 / Read-Only Environment Pre-Check]' -ForegroundColor Cyan
$BootMode = 'Unknown'
try {
    $peType = (Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Control' -Name 'PEFirmwareType' -ErrorAction SilentlyContinue).PEFirmwareType
    if ($peType -eq 2) { $BootMode = 'UEFI' }
    elseif ($peType -eq 1) { $BootMode = 'Legacy' }
} catch {}
if ($BootMode -eq 'Unknown') {
    try {
        $bcd = (& bcdedit /enum '{current}' 2>$null) -join "`n"
        if ($bcd -match 'winload\.efi') { $BootMode = 'UEFI' }
        elseif ($bcd -match 'winload\.exe') { $BootMode = 'Legacy' }
    } catch {}
}

$DiskStyle = 'Unknown'
$DiskInfoStr = 'Unknown'
try {
    $sysDrive = $env:SystemDrive.TrimEnd(':')
    $part = Get-Partition -DriveLetter $sysDrive -ErrorAction Stop
    $disk = Get-Disk -Number $part.DiskNumber -ErrorAction Stop
    $DiskStyle = [string]$disk.PartitionStyle
    $DiskInfoStr = "Disk #$($disk.Number) ($DiskStyle) - $($disk.Model)"
} catch {
    try {
        $ld = Get-CimInstance -Query "ASSOCIATORS OF {Win32_LogicalDisk.DeviceID='$($env:SystemDrive)'} WHERE AssocClass=Win32_LogicalDiskToPartition" -ErrorAction Stop | Select-Object -First 1
        if ($ld) {
            if ($ld.Type -match 'GPT') { $DiskStyle = 'GPT' } else { $DiskStyle = 'MBR' }
            $DiskInfoStr = "Disk #$($ld.DiskIndex) ($DiskStyle)"
        }
    } catch {}
}
$IsUefiGpt = ($BootMode -eq 'UEFI' -and $DiskStyle -eq 'GPT')
$IsLegacyOrMbr = ($BootMode -eq 'Legacy' -or $DiskStyle -eq 'MBR')

$BbManuf = ''; $BbProd = ''; $BbVer = ''; $BiosVer = ''; $BiosDate = ''
try {
    $b = Get-CimInstance Win32_BaseBoard -ErrorAction Stop
    $s = Get-CimInstance Win32_BIOS -ErrorAction Stop
    $BbManuf = [string]$b.Manufacturer; $BbProd = [string]$b.Product; $BbVer = [string]$b.Version
    $BiosVer = [string]$s.SMBIOSBIOSVersion
    if ($s.ReleaseDate) { $BiosDate = $s.ReleaseDate.ToString('yyyy-MM-dd') }
    Write-Host ('  主板 Board   : ' + $BbManuf + ' ' + $BbProd + '  Rev. ' + $BbVer) -ForegroundColor White
    Write-Host ('  BIOS 版本    : ' + $BiosVer + '  (' + $(if ($BiosDate) { $BiosDate } else { 'N/A' }) + ')') -ForegroundColor White
} catch {
    Write-Host '  主板 Board   : (无法读取 WMI SMBIOS 信息)' -ForegroundColor DarkGray
}

$SocketCount = 0; $CpuSummary = 'Unknown'
try {
    $cpus = @(Get-CimInstance Win32_Processor -ErrorAction Stop)
    $SocketCount = $cpus.Count
    if ($SocketCount -gt 0) { $CpuSummary = "$SocketCount x $($cpus[0].Name.Trim())" }
} catch {}
$MemType = 'Unknown'; $MemSummary = 'Unknown'
try {
    $mems = @(Get-CimInstance Win32_PhysicalMemory -ErrorAction Stop)
    if ($mems.Count -gt 0) {
        $totalGb = [math]::Round((($mems | Measure-Object -Property Capacity -Sum).Sum) / 1GB, 0)
        $types = @($mems | ForEach-Object { if ($_.SMBIOSMemoryType -eq 26) { 'DDR4' } elseif ($_.SMBIOSMemoryType -eq 24) { 'DDR3' } elseif ($_.MemoryType -eq 24) { 'DDR3' } elseif ($_.MemoryType -eq 26) { 'DDR4' } else { '' } } | Where-Object { $_ } | Select-Object -Unique)
        if ($types.Count -eq 1) { $MemType = $types[0] } elseif ($types.Count -gt 1) { $MemType = ($types -join '/') }
        $MemSummary = "$MemType ${totalGb}GB ($($mems.Count) DIMMs)"
    }
} catch {}
Write-Host ('  CPU / 内存   : ' + $CpuSummary + ' | ' + $MemSummary) -ForegroundColor White

$GpuNames = @()
try {
    $gpus = @(Get-CimInstance Win32_VideoController -ErrorAction Stop)
    foreach ($g in $gpus) { if ($g.Name) { $GpuNames += $g.Name.Trim() } }
} catch {}
Write-Host ('  显卡 GPU     : ' + $(if ($GpuNames.Count -gt 0) { $GpuNames -join ' + ' } else { 'Unknown' })) -ForegroundColor White

$BootColor = if ($IsUefiGpt) { 'Green' } elseif ($IsLegacyOrMbr) { 'Red' } else { 'Yellow' }
Write-Host ('  引导 / 磁盘  : ' + $BootMode + ' | ' + $DiskInfoStr) -ForegroundColor $BootColor

$HwIds = @()
try {
    $pnp = @(Get-CimInstance Win32_PnPEntity -Filter "PNPClass='System' OR PNPClass='Net'" -ErrorAction Stop)
    foreach ($dev in $pnp) {
        if ($dev.PNPDeviceID -match '^PCI\\VEN_(8086|10EC)&DEV_([0-9A-F]{4})') {
            if ($Matches[2] -match '^8D4' -or $dev.Name -match 'LPC|C610|X99|Realtek|Intel\(R\) Ethernet|2\.5GbE|GBE') {
                $HwIds += "$($dev.Name) [$($Matches[1]):$($Matches[2])]"
            }
        }
    }
} catch {}
if ($HwIds.Count -gt 0) {
    Write-Host ('  芯片组/网卡  : ' + (($HwIds | Select-Object -Unique | Select-Object -First 3) -join ' ; ')) -ForegroundColor DarkCyan
}
Write-Host ''

if ($IsLegacyOrMbr) {
    Write-Host '  [!] 引导预警 / BOOT COMPATIBILITY WARNING:' -ForegroundColor Red
    Write-Host "      当前系统为 $BootMode + $DiskStyle 模式！" -ForegroundColor Yellow
    Write-Host '      若选择 [1] 甜点版（默认关闭 CSM），刷完重启将直接进入 BIOS 找不到系统引导，老无 GOP 显卡还可能黑屏！' -ForegroundColor Red
    Write-Host '      => 强烈建议优先选择 [2] _DEF 原版默认版（保持 CSM 开启），或先用 mbr2gpt 转换 GPT 并启用 UEFI 后再切甜点版。' -ForegroundColor Green
    Write-Host ''
} elseif ($IsUefiGpt) {
    Write-Host '  [OK] 当前为 UEFI + GPT 引导，满足甜点版纯 UEFI 与原生 ReBAR 前置条件；若显卡支持 UEFI GOP，推荐选 [1] 甜点版。' -ForegroundColor Green
    Write-Host ''
} else {
    Write-Host '  [i] 未能确认引导模式/分区表：若不确定显卡是否支持 UEFI GOP 或系统盘是否为 GPT，建议先选 [2] _DEF 保底亮机。' -ForegroundColor Yellow
    Write-Host ''
}

# ---------- WMI/SMBIOS & Hardware Cross-Check ----------
$HwRiskLevel = 'OK'
$HwRiskReasons = @()
$CombinedVer = "$BbVer $BiosVer".Trim()
$IsGenericProd = ($BbProd -eq '' -or $BbProd -match 'Default string|To be filled|^INTEL$|^X99$|^X99M$')
if ($BoardPrecheck.SharedFidSiblings.Count -gt 0) {
    Write-Host ('  [共 $FID 提示] 本板 $FID (' + $BoardPrecheck.Fid + ') 与以下主板共用：' + ($BoardPrecheck.SharedFidSiblings -join '、')) -ForegroundColor Yellow
    Write-Host '                 刷写前请务必确认 PCB 丝印型号完全一致，切勿混刷！' -ForegroundColor Yellow
}
if ($BoardPrecheck.DangerProductRegex -and $BbProd -and ($BbProd -match $BoardPrecheck.DangerProductRegex)) {
    $HwRiskLevel = 'HIGH'
    $HwRiskReasons += "检测到 SMBIOS 主板型号 '$BbProd' 属于不兼容的同族/共 FID 型号！"
}
if ($BoardPrecheck.DangerVersionRegex -and $CombinedVer -and ($CombinedVer -match $BoardPrecheck.DangerVersionRegex)) {
    $HwRiskLevel = 'HIGH'
    $HwRiskReasons += "检测到当前版本信息 '$CombinedVer' 疑似为不兼容硬件批次（如 V1/V2/V3 与 V6.0 互刷风险）！"
}
if ($BoardPrecheck.DangerBiosDate -and $BiosDate -eq $BoardPrecheck.DangerBiosDate) {
    $HwRiskLevel = 'HIGH'
    $HwRiskReasons += "检测到当前 BIOS 日期 '$BiosDate' 疑似属于不兼容批次固件！"
}
if ($BoardPrecheck.ExpectedMemory -ne 'ANY' -and $MemType -in @('DDR3','DDR4') -and $MemType -ne $BoardPrecheck.ExpectedMemory) {
    $HwRiskLevel = 'HIGH'
    $HwRiskReasons += "检测到当前系统内存为 $MemType，但本固件适用 $($BoardPrecheck.ExpectedMemory) 主板！"
}
if ($BoardPrecheck.ExpectedSockets -eq 1 -and $SocketCount -gt 1) {
    $HwRiskLevel = 'HIGH'
    $HwRiskReasons += "检测到当前为 $SocketCount 路多处理器系统，而本固件为单路主板固件！"
}
if ($HwRiskLevel -eq 'OK' -and $BoardPrecheck.ExpectedProductRegex -and -not $IsGenericProd -and ($BbProd -notmatch $BoardPrecheck.ExpectedProductRegex)) {
    $HwRiskLevel = 'WARN'
    $HwRiskReasons += "当前 SMBIOS 型号 '$BbProd' 与目标主板预期不完全一致（若原厂底包或其它魔改固件修改过 DMI 请人工核对 PCB 丝印）。"
}
if ($BoardPrecheck.PcbCheckNote) {
    $noteColor = if ($HwRiskLevel -eq 'HIGH') { 'Red' } else { 'Yellow' }
    Write-Host ('  [PCB 核对] ' + $BoardPrecheck.PcbCheckNote) -ForegroundColor $noteColor
}
if ($HwRiskLevel -eq 'HIGH') {
    Write-Host '  [高危冲突 WARNING] 硬件交叉检测发现高危不匹配：' -ForegroundColor Red
    foreach ($r in $HwRiskReasons) { Write-Host ('    - ' + $r) -ForegroundColor Red }
} elseif ($HwRiskLevel -eq 'WARN') {
    Write-Host '  [型号核对提示] ' -ForegroundColor Yellow
    foreach ($r in $HwRiskReasons) { Write-Host ('    - ' + $r) -ForegroundColor Yellow }
}
Write-Host ''
# ---------- Variant Selection ----------
Write-Host '[请选择刷写版本 / Select Firmware Variant]' -ForegroundColor Yellow
foreach ($v in $Variants) {
    $hdrColor = 'Cyan'
    if ([int]$v.Key % 2 -eq 1) { $hdrColor = 'Green' }
    $recTag = ''
    $isDefVar = ($v.Img -match '_DEF(_|\.)')
    if ($IsLegacyOrMbr -and $isDefVar) {
        $recTag = '  << [推荐: Legacy/MBR 防黑屏不进系统]'
        $hdrColor = 'Yellow'
    } elseif ($IsUefiGpt -and ($v.Key -eq '1' -or $v.Img -match '_NATIVE_8M')) {
        $recTag = '  << [推荐: UEFI+GPT 匹配]'
    }
    Write-Host ('  ' + $v.Label + $recTag) -ForegroundColor $hdrColor
    foreach ($d in $v.Desc) {
        Write-Host ('      ' + $d) -ForegroundColor Gray
    }
}
Write-Host ''
Write-Host -NoNewline $MenuPrompt -ForegroundColor Yellow
$Choice = Read-Host
$Selected = $null
foreach ($v in $Variants) {
    if ($Choice -eq $v.Key) {
        $Selected = $v
        break
    }
}
if ($null -eq $Selected) {
    Write-Host '已取消或无效选项 / Cancelled or invalid selection.' -ForegroundColor DarkYellow
    Wait-KeyExit 0
}
$TargetImg = $Selected.Img
Write-Host ('已选择镜像 / Selected image: ' + $TargetImg) -ForegroundColor Green
if ($IsLegacyOrMbr -and ($TargetImg -notmatch '_DEF(_|\.)')) {
    Write-Host ''
    Write-Host '[警告] 当前为 Legacy/MBR 系统，所选镜像默认关闭 CSM！刷完重启大概率直接进 BIOS 找不到系统引导。' -ForegroundColor Red
    Write-Host -NoNewline '确认仍要继续刷入此关闭 CSM 的版本? 输入 Y 继续，其他键取消 [Y/N]: ' -ForegroundColor Yellow
    $CsmAck = Read-Host
    if ("$CsmAck".Trim().ToUpperInvariant() -ne 'Y') {
        Write-Host '已取消刷写，请重新运行并选择 [2] _DEF 版本 / Cancelled.' -ForegroundColor DarkYellow
        Wait-KeyExit 0
    }
}
Write-Host ''

# ---------- Required Files ----------
$ReqFiles = @($TargetImg, 'fptw64.exe', 'fparts.txt', 'idrvdll32e.DLL', 'pmxdll32e.DLL')
$Missing = @()
foreach ($f in $ReqFiles) {
    if (-not (Test-Path -LiteralPath $f)) {
        Write-Host ('[错误 ERROR] 缺少必要文件 / Missing required file: ' + $f) -ForegroundColor Red
        $Missing += $f
    }
}
if ($Missing.Count -gt 0) {
    Write-Host '请确保解压完整目录后再运行本脚本 / Extract the full kit before running.' -ForegroundColor Yellow
    Wait-KeyExit 1
}

# ---------- Compatibility & Safety Notices ----------
if ($NoticeLines.Count -gt 0) {
    $HasHeader = ($NoticeLines[0] -match '^\[')
    if (-not $HasHeader) {
        Write-Host '[重要提示 / Important Notice]' -ForegroundColor Yellow
    }
    foreach ($nl in $NoticeLines) {
        $rendered = $nl.Replace('%TARGET_IMG%', $TargetImg)
        $trimmed = $rendered.TrimStart()
        $outLine = if ($rendered -match '^\s') { $rendered } else { '  ' + $trimmed }
        if ($trimmed -match '^\[重要') {
            Write-Host $trimmed -ForegroundColor Yellow
        } elseif ($trimmed -match '严禁|切勿断电|Do NOT flash|Do NOT power off|\[警告|WARNING') {
            Write-Host $outLine -ForegroundColor Red
        } elseif ($trimmed -match '^[0-9]+\.|^说明') {
            Write-Host $outLine -ForegroundColor Yellow
        } elseif ($trimmed -eq '') {
            Write-Host ''
        } elseif ($trimmed -match '^[\x20-\x7E]+$') {
            Write-Host $outLine -ForegroundColor DarkGray
        } else {
            Write-Host $outLine -ForegroundColor Yellow
        }
    }
    Write-Host ''
}

# ---------- Confirmation ----------
$AckPromptRendered = $AckPrompt.Replace('%TARGET_IMG%', $TargetImg)
Write-Host -NoNewline $AckPromptRendered -ForegroundColor Yellow
$Ack = Read-Host
if ("$Ack".Trim().ToUpperInvariant() -ne 'Y') {
    Write-Host '已取消刷写 / Flashing cancelled.' -ForegroundColor DarkYellow
    Wait-KeyExit 0
}
if ($HwRiskLevel -eq 'HIGH') {
    Write-Host ''
    Write-Host '[高危防误刷二次确认 / SECONDARY CONFIRMATION REQUIRED]' -ForegroundColor Red
    foreach ($r in $HwRiskReasons) { Write-Host ('  * ' + $r) -ForegroundColor Red }
    if ($BoardPrecheck.PcbCheckNote) { Write-Host ('  * ' + $BoardPrecheck.PcbCheckNote) -ForegroundColor Yellow }
    Write-Host -NoNewline '若确认硬件丝印无误并强行继续，请输入 CONFIRM (全大写)，其他键中止: ' -ForegroundColor Red
    $Ack2 = Read-Host
    if ("$Ack2".Trim() -cne 'CONFIRM') {
        Write-Host '已安全中止刷写 / Aborted on secondary hardware guard.' -ForegroundColor DarkYellow
        Wait-KeyExit 0
    }
}

# ---------- [1/3] Backup ----------
if (Test-Path -LiteralPath $BackupFile) {
    Remove-Item -LiteralPath $BackupFile -Force -ErrorAction SilentlyContinue
}
Write-Host ''
Write-Host '[1/3] 正在备份当前 8MB BIOS 区 / Backing up current BIOS region...' -ForegroundColor Cyan
if ($FptRegionArg) {
    & .\fptw64.exe -d $BackupFile $FptRegionArg
} else {
    & .\fptw64.exe -d $BackupFile
}
if ($LASTEXITCODE -ne 0 -or -not (Test-Path -LiteralPath $BackupFile)) {
    Write-Host ''
    Write-Host '[错误 ERROR] 备份失败，已中止刷写 / BACKUP FAILED. Do NOT flash.' -ForegroundColor Red
    Wait-KeyExit 1
}

$BakSize = (Get-Item -LiteralPath $BackupFile).Length
if ($BakSize -ne $ExpectedSize) {
    Write-Host ''
    Write-Host ('[高危拦截 ABORT] 当前闪存备份大小为 ' + $BakSize + ' 字节，非标准 ' + $ExpectedSize + ' 字节') -ForegroundColor Red
    Write-Host '当前闪存分区布局与目标固件不一致，已强制中止刷写以防变砖' -ForegroundColor Red
    Write-Host ('Flash size is ' + $BakSize + ' bytes, expected ' + $ExpectedSize + '. Aborting.') -ForegroundColor Red
    Wait-KeyExit 1
}

if (-not (Test-Path -LiteralPath $InitialBackupFile)) {
    Copy-Item -LiteralPath $BackupFile -Destination $InitialBackupFile -Force
}
Write-Host ('备份校验通过 ' + $ExpectedSize.ToString('N0') + ' 字节 / Backup verified: ' + $BackupFile) -ForegroundColor Green

# ---------- [2/3] Flash ----------
Write-Host ''
Write-Host ('[2/3] 正在刷入 ' + $TargetImg + ' / Writing ' + $TargetImg + '...') -ForegroundColor Cyan
Write-Host '当 FPT 询问是否继续时请按 Y / Press Y when FPT asks to continue.' -ForegroundColor Yellow
if ($FptRegionArg) {
    & .\fptw64.exe -f $TargetImg $FptRegionArg
} else {
    & .\fptw64.exe -f $TargetImg
}
if ($LASTEXITCODE -ne 0) {
    Write-Host ''
    Write-Host '[错误 ERROR] 刷写失败！请记录上方报错信息，切勿贸然断电' -ForegroundColor Red
    if ($ShowErr280Hint) {
        Write-Host '若上方提示 Error 280，说明主板 ME 区域处于锁定状态，属正常硬件保护，请改用 BIOS_ONLY 脚本仅刷 8MB BIOS 区' -ForegroundColor Yellow
    }
    Write-Host 'FLASH FAILED. Note the error above before powering off.' -ForegroundColor Red
    Wait-KeyExit 1
}

# ---------- [3/3] Verify ----------
Write-Host ''
Write-Host '[3/3] 正在回读校验写入完整性 / Verifying flashed BIOS region...' -ForegroundColor Cyan
if (Test-Path -LiteralPath $VerifyTmp) {
    Remove-Item -LiteralPath $VerifyTmp -Force -ErrorAction SilentlyContinue
}
if ($FptRegionArg) {
    & .\fptw64.exe -d $VerifyTmp $FptRegionArg | Out-Null
} else {
    & .\fptw64.exe -d $VerifyTmp | Out-Null
}
if ($LASTEXITCODE -ne 0 -or -not (Test-Path -LiteralPath $VerifyTmp)) {
    Write-Host ''
    Write-Host ('[警告 WARNING] 回读比对未通过！切勿重启，请立即重新执行刷写或刷回备份 ' + $BackupFile) -ForegroundColor Red
    Write-Host ('VERIFY FAILED. Do NOT reboot. Re-flash or restore ' + $BackupFile + '.') -ForegroundColor Red
    Wait-KeyExit 1
}
$HashSrc = (Get-FileHash -LiteralPath $TargetImg -Algorithm SHA256).Hash
$HashDst = (Get-FileHash -LiteralPath $VerifyTmp -Algorithm SHA256).Hash
if ($HashSrc -ne $HashDst) {
    Write-Host ''
    Write-Host ('[警告 WARNING] 回读比对未通过！切勿重启，请立即重新执行刷写或刷回备份 ' + $BackupFile) -ForegroundColor Red
    Write-Host ('VERIFY FAILED (SHA256 mismatch). Do NOT reboot. Re-flash or restore ' + $BackupFile + '.') -ForegroundColor Red
    Wait-KeyExit 1
}
Remove-Item -LiteralPath $VerifyTmp -Force -ErrorAction SilentlyContinue

# ---------- Done ----------
Write-Host ''
Write-Host $Sep -ForegroundColor Green
for ($idx = 0; $idx -lt $DoneLines.Count; $idx++) {
    $dl = $DoneLines[$idx]
    if ($idx -eq 0) {
        Write-Host ('  ' + $dl) -ForegroundColor Green
    } elseif ($dl -match '^[\x20-\x7E]+$') {
        Write-Host ('  ' + $dl) -ForegroundColor Gray
    } else {
        Write-Host ('  ' + $dl) -ForegroundColor White
    }
}
Write-Host $Sep -ForegroundColor Green
Wait-KeyExit 0
