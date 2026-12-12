@echo off
setlocal
set "FLASH_BAT=%~f0"
title HSGM X99 (PF7)     - Full-Image BIOS Flash - Windows FPT 9.1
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
    '火神革命 X99 (PF7) - Windows 整片刷写 BIOS（FPT 9.1）'
    'HSGM X99 (PF7)     - Full-Image BIOS Flash - Windows FPT 9.1'
    '刷写镜像 / Image: PF7ZH.ROM / PF7ZH_DEF.ROM / PF7ZH_NATIVE* （16MB 全片 FD + ME + BIOS）'
)
$Variants = @(
    @{ Key = '1'; Label = '[1] ReBarDxe 甜点默认版   (PF7ZH.ROM)'; Desc = @(); Img = 'PF7ZH.ROM' }
    @{ Key = '2'; Label = '[2] ReBarDxe 原版默认版   (PF7ZH_DEF.ROM)  [老显卡/无 GOP 兼容]'; Desc = @(); Img = 'PF7ZH_DEF.ROM' }
    @{ Key = '3'; Label = '[3] 原生 ReBAR 甜点默认版 (PF7ZH_NATIVE.ROM)  [免 ReBarState.exe]'; Desc = @(); Img = 'PF7ZH_NATIVE.ROM' }
    @{ Key = '4'; Label = '[4] 原生 ReBAR 原版默认版 (PF7ZH_NATIVE_DEF.ROM)  [免工具 + 老显卡兼容]'; Desc = @(); Img = 'PF7ZH_NATIVE_DEF.ROM' }
)
$MenuPrompt = '请输入选项编号 [1-4] (其他键退出): '
$NoticeLines = @(
    '本脚本将依次执行 / This script will:'
    '  1. 备份当前主板整片固件至 BACKUP_FULL_PRE_PF7.BIN'
    '  2. 写入 16MB 完整镜像 %TARGET_IMG%'
    '请先将本目录置于纯英文短路径（如 C:\PF7\）再运行，避免路径含中文导致 FPT 报错。'
    ''
    '[警告 / WARNING] 刷写期间切勿断电或重启，建议接入稳定电源/UPS！'
    'Do NOT power off or reboot during flashing. Use a UPS if possible.'
)
$AckPrompt = '确认继续整片写入 16MB %TARGET_IMG%? 输入 Y 确认，其他键退出 [Y/N]: '
$DoneLines = @(
    '刷写完成！请重启并清 CMOS 或在 BIOS 中加载默认设置。'
    'Flash completed. Reboot and clear CMOS / Load Optimized Defaults.'
)
$BackupFile = 'BACKUP_FULL_PRE_PF7.BIN'
$InitialBackupFile = 'BACKUP_INITIAL_FULL_16M.BIN'
$ExpectedSize = 16777216
$VerifyTmp = 'VERIFY_TMP_16M.BIN'
$FptRegionArg = $null
$ShowErr280Hint = $true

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

# ---------- Variant Selection ----------
Write-Host '[请选择刷写版本 / Select Firmware Variant]' -ForegroundColor Yellow
foreach ($v in $Variants) {
    $hdrColor = 'Cyan'
    if ([int]$v.Key % 2 -eq 1) { $hdrColor = 'Green' }
    Write-Host ('  ' + $v.Label) -ForegroundColor $hdrColor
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

# ---------- Hardware Pre-Check ----------
Write-Host '[环境检测 / Hardware Pre-Check]' -ForegroundColor Cyan
try {
    $b = Get-CimInstance Win32_BaseBoard -ErrorAction Stop
    $s = Get-CimInstance Win32_BIOS -ErrorAction Stop
    Write-Host -NoNewline '  主板 Board : ' -ForegroundColor Gray
    Write-Host ($b.Manufacturer + ' ' + $b.Product + '  Rev. ' + $b.Version) -ForegroundColor White
    Write-Host -NoNewline '  BIOS 版本  : ' -ForegroundColor Gray
    Write-Host $s.SMBIOSBIOSVersion -ForegroundColor White
    Write-Host -NoNewline '  BIOS 日期  : ' -ForegroundColor Gray
    if ($s.ReleaseDate) {
        Write-Host $s.ReleaseDate.ToString('yyyy-MM-dd') -ForegroundColor White
    } else {
        Write-Host 'N/A' -ForegroundColor DarkGray
    }
} catch {
    Write-Host '  (无法读取 WMI 主板信息 / Unable to query WMI SMBIOS info)' -ForegroundColor DarkGray
}
Write-Host ''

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

# ---------- [1/3] Backup ----------
if (Test-Path -LiteralPath $BackupFile) {
    Remove-Item -LiteralPath $BackupFile -Force -ErrorAction SilentlyContinue
}
Write-Host ''
Write-Host '[1/3] 正在备份当前 16MB 完整固件 / Backing up full 16MB flash...' -ForegroundColor Cyan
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
Write-Host '[3/3] 正在回读校验写入完整性 / Verifying flashed 16MB image...' -ForegroundColor Cyan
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
