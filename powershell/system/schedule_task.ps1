<#
.SYNOPSIS
    Register a Windows Scheduled Task to run a Python or PowerShell script on a schedule.

.PARAMETER TaskName
    Name for the scheduled task (shown in Task Scheduler).

.PARAMETER ScriptPath
    Full path to the .py or .ps1 script to run.

.PARAMETER TriggerTime
    Time to run daily (24h format, e.g. "06:00").

.PARAMETER RunAs
    User account to run the task as (default: SYSTEM).

.EXAMPLE
    .\schedule_task.ps1 -TaskName "DailyReport" -ScriptPath "C:\Scripts\run_report.py" -TriggerTime "07:00"
#>

param(
    [Parameter(Mandatory=$true)]  [string]$TaskName,
    [Parameter(Mandatory=$true)]  [string]$ScriptPath,
    [string]$TriggerTime = "06:00",
    [string]$RunAs = "SYSTEM"
)

$ext = [System.IO.Path]::GetExtension($ScriptPath).ToLower()

if ($ext -eq ".py") {
    $python = (Get-Command python -ErrorAction SilentlyContinue)?.Source
    if (-not $python) { Write-Error "Python not found in PATH"; exit 1 }
    $action = New-ScheduledTaskAction -Execute $python -Argument "`"$ScriptPath`""
} elseif ($ext -eq ".ps1") {
    $action = New-ScheduledTaskAction -Execute "powershell.exe" -Argument "-NonInteractive -File `"$ScriptPath`""
} else {
    Write-Error "Unsupported script type: $ext"
    exit 1
}

$trigger = New-ScheduledTaskTrigger -Daily -At $TriggerTime
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -RunOnlyIfNetworkAvailable:$false

Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger $trigger `
    -Settings $settings -RunLevel Highest -User $RunAs -Force

Write-Host "Scheduled task '$TaskName' registered to run at $TriggerTime daily."
