<#
.SYNOPSIS
The daily scan, from this PC. Google refuses GitHub's servers since 17 Dec 2026 (D-91), so this is the main host and
the GitHub workflow is the fallback.

.DESCRIPTION
-Install makes a clone of its own in ~\radar-scan with its own Python environment and .env, then registers the daily
Windows task. Run without -Install (what the task does), it brings that clone up to date, scans and pushes.
A healthy scan is run twice: the day's cache answers the second run, which asks Google only for what the first missed.
An unhealthy scan never replaces a scan that was published while it ran.
The log of the last run is ~\radar-scan.log.

.EXAMPLE
powershell -ExecutionPolicy Bypass -File scripts\run-scan.ps1 -Install
#>
param([switch]$Install, [string]$Clone = "$HOME\radar-scan", [string]$At = '02:00', [string]$ScanArgs = '')

$ErrorActionPreference = 'Stop'
$TaskName = 'SpontaneousTravelRadar'
$Repo = Split-Path $PSScriptRoot -Parent

function Invoke-Checked {
    $exe, $rest = $args
    & $exe @rest
    if ($LASTEXITCODE -ne 0) { throw "$exe $rest failed with exit code $LASTEXITCODE" }
}

function Sync-Main {
    git pull --rebase @args origin main | Out-Host
    if ($LASTEXITCODE -eq 0) { return $true }
    git rebase --abort | Out-Host
    return $false
}

if ($Install) {
    if (-not (Test-Path $Clone)) { Invoke-Checked git clone (git -C $Repo remote get-url origin) $Clone }
    Set-Content "$Clone\.git\info\attributes" "data/** -merge`nhits/** -merge" -Encoding ascii
    Copy-Item "$Repo\.env" "$Clone\.env"
    Invoke-Checked uv venv --python 3.12 --allow-existing "$Clone\.venv"
    Invoke-Checked uv pip install --python "$Clone\.venv\Scripts\python.exe" -e $Clone
    $action = New-ScheduledTaskAction -Execute 'powershell.exe' `
        -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$Clone\scripts\run-scan.ps1`" -Clone `"$Clone`""
    $settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -WakeToRun -AllowStartIfOnBatteries `
        -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Hours 3)
    Register-ScheduledTask -TaskName $TaskName -Action $action -Settings $settings -Force `
        -Trigger (New-ScheduledTaskTrigger -Daily -At $At)
    exit 0
}

if ((Resolve-Path $Repo).Path -ne (Resolve-Path $Clone).Path) {
    throw "Run the copy in $Clone (run with -Install once to make it): this script discards uncommitted work in its own folder."
}
Set-Location $Clone
Start-Transcript "$Clone.log" | Out-Null
try {
    $python = "$Clone\.venv\Scripts\python.exe"
    Invoke-Checked git reset --hard
    Invoke-Checked git fetch origin main
    if (-not (Sync-Main -X theirs)) { Invoke-Checked git reset --hard origin/main }
    Invoke-Checked git push origin HEAD:main
    Invoke-Checked uv pip install --quiet --python $python -e .
    & $python scripts\watchdog.py --scan
    if ($LASTEXITCODE -eq 0) { return }
    $scan = @('-m', 'radar.main', 'scan') + ($ScanArgs -split ' ' -ne '')
    Invoke-Checked $python @scan
    & $python scripts\watchdog.py --scan
    if ($LASTEXITCODE -eq 0) { Invoke-Checked $python @scan }
    Invoke-Checked git add data hits
    Invoke-Checked git commit --quiet -m "chore: data scan $(Get-Date -Format yyyy-MM-dd) (pc)"
    & $python scripts\watchdog.py --scan
    $healthy = $LASTEXITCODE -eq 0
    $strategy = if ($healthy) { '-X', 'theirs' } else { @() }
    foreach ($try in 1..5) {
        if (Sync-Main @strategy) {
            Invoke-Checked $python -m radar.main export
            Invoke-Checked git add data hits
            Invoke-Checked git commit --quiet --amend --no-edit
            git push origin HEAD:main
            if ($LASTEXITCODE -eq 0) { break }
        }
        if (-not $healthy) {
            Invoke-Checked git reset --hard origin/main
            throw 'the scan is not healthy and could not be published, so it is dropped'
        }
        if ($try -eq 5) { throw 'the scan is committed here but not published; the next run tries again' }
        Start-Sleep 30
    }
    if (-not $healthy) { throw 'the scan was published, but it is not healthy' }
} finally {
    Stop-Transcript | Out-Null
}
