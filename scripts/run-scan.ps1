<#
.SYNOPSIS
The daily scan, from this PC. Google refuses GitHub's servers since 17 Dec 2026 (D-91), so this is the main host and
the GitHub workflow is the fallback.

.DESCRIPTION
-Install makes a clone of its own in ~\radar-scan with its own Python environment and .env, marks it as the scan's, and
registers the Windows task, which runs daily while the owner is signed in, and again two minutes after sign-in to finish a scan a
restart cut off (it stops at once when today's scan is healthy). Run without -Install (what the task does), it
updates that clone, scans, and publishes with radar/publish.py. A folder without the mark is refused, because publishing
discards uncommitted work.
The log of the last run is ~\radar-scan.log.

.EXAMPLE
powershell -ExecutionPolicy Bypass -File scripts\run-scan.ps1 -Install
#>
param([switch]$Install, [string]$Clone = "$HOME\radar-scan", [string]$At = '02:00',
      [string]$TaskName = 'SpontaneousTravelRadar', [string]$ScanArgs = '')

$ErrorActionPreference = 'Stop'
'GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE', 'GIT_COMMON_DIR', 'GIT_OBJECT_DIRECTORY', 'GIT_ALTERNATE_OBJECT_DIRECTORIES',
'GIT_NAMESPACE', 'GIT_PREFIX' | ForEach-Object { Remove-Item "Env:$_" -ErrorAction SilentlyContinue }
$Repo = Split-Path $PSScriptRoot -Parent

function Invoke-Checked {
    $exe, $rest = $args
    & $exe @rest
    if ($LASTEXITCODE -ne 0) { throw "$exe $rest failed with exit code $LASTEXITCODE" }
}

$Marker = "$Clone\.git\radar-scan-clone"

if ($Install) {
    if (-not (Test-Path $Clone)) {
        $url = git -C $Repo remote get-url origin
        Invoke-Checked git clone $url $Clone
        Set-Content $Marker $url -NoNewline -Encoding ascii
    }
    if (-not (Test-Path $Marker)) { throw "$Clone exists and is not a radar scan clone: nothing was changed." }
    Copy-Item "$Repo\.env" "$Clone\.env"
    Invoke-Checked uv venv --python 3.12 --allow-existing "$Clone\.venv"
    Invoke-Checked uv pip install --python "$Clone\.venv\Scripts\python.exe" -e $Clone
    $action = New-ScheduledTaskAction -Execute 'powershell.exe' `
        -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$Clone\scripts\run-scan.ps1`" -Clone `"$Clone`""
    $settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -WakeToRun -AllowStartIfOnBatteries `
        -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Hours 3) `
        -RestartCount 3 -RestartInterval (New-TimeSpan -Minutes 15)
    $atSignIn = New-ScheduledTaskTrigger -AtLogOn -User "$env:USERDOMAIN\$env:USERNAME"
    $atSignIn.Delay = 'PT2M'
    $triggers = (New-ScheduledTaskTrigger -Daily -At $At), $atSignIn
    Register-ScheduledTask -TaskName $TaskName -Action $action -Settings $settings -Force -Trigger $triggers
    exit 0
}

if (-not (Test-Path $Marker)) { throw "$Clone is not a radar scan clone (run with -Install once to make it): nothing was changed." }
Set-Location $Clone
Start-Transcript "$Clone.log" | Out-Null
try {
    $python = "$Clone\.venv\Scripts\python.exe"
    Invoke-Checked $python -m radar.publish sync
    Invoke-Checked uv pip install --quiet --python $python -e .
    & $python scripts\watchdog.py --scan
    if ($LASTEXITCODE -eq 0) { return }
    $scan = @('-m', 'radar.main', 'scan') + ($ScanArgs -split ' ' -ne '')
    Invoke-Checked $python @scan
    Invoke-Checked $python -m radar.publish scan "chore: data scan $(Get-Date -Format yyyy-MM-dd) (pc)"
    & $python scripts\watchdog.py --scan
} finally {
    Stop-Transcript | Out-Null
}
