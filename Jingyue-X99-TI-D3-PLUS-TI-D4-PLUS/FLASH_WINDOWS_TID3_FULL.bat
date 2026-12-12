@echo off
setlocal
set "FLASH_BAT=%~f0"
title JGINYUE X99-TI D3 PLUS (J99TI302) - Full 16MB Flash (Stock IFD/ME + Modded BIOS)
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
    '精粤 JGINYUE X99-TI D3 PLUS (J99TI302) - 整片刷写魔改版（16MB FD+ME+BIOS）'
    'JGINYUE X99-TI D3 PLUS (J99TI302) - Full 16MB Flash (Stock IFD/ME + Modded BIOS)'
    '刷写镜像 / Image: TID3ZH.ROM / TID3ZH_DEF.ROM （前 8MB 与原厂底包一致，后 8MB 为魔改 BIOS）'
)
$Variants = @(
    @{ Key = '1'; Label = '[1] 甜点默认版 / Sweet-spot Defaults (TID3ZH.ROM)'; Desc = @('默认关闭 CSM、开启 Above 4G/ReBAR 及鸡血/C-State/ASPM 调优（现代 UEFI 显卡推荐）'); Img = 'TID3ZH.ROM' }
    @{ Key = '2'; Label = '[2] 原版默认版 / Stock Defaults      (TID3ZH_DEF.ROM)'; Desc = @('保持原厂默认设置（老显卡/无 GOP 兼容防黑屏，保留全部魔改功能与菜单解锁）'); Img = 'TID3ZH_DEF.ROM' }
)
$MenuPrompt = '请输入选项编号 [1/2] (其他键退出): '
$NoticeLines = @(
    '建议优先使用 FLASH_WINDOWS_TID3_BIOS_ONLY.bat 仅刷 8MB BIOS 区。'
    '本脚本适用于需要完整写入 16MB 镜像的场景。'
    ''
    '[警告 / WARNING] 刷写期间切勿断电或重启，建议接入稳定电源/UPS！'
)
$AckPrompt = '确认继续整片写入 16MB %TARGET_IMG%? 输入 Y 确认，其他键退出 [Y/N]: '
$DoneLines = @(
    '刷写完成！请关机断电清 CMOS（或进 BIOS 按 F3 加载优化默认值并保存）。'
    '注意：本版采用官方原生 PciBus Resizable BAR，无需再运行 ReBarState.exe。'
)
$BackupFile = 'BACKUP_PRE_TID3.BIN'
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
