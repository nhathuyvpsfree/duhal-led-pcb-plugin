[CmdletBinding(SupportsShouldProcess = $true)]
param()
$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'Common.ps1')
$taskName = Get-DuhalUpdateTaskName
if ($PSCmdlet.ShouldProcess($taskName, 'Disable automatic DUHAL PCB LED updates')) {
    $task = Get-ScheduledTask -TaskName $taskName -ErrorAction SilentlyContinue
    if ($task) { Unregister-ScheduledTask -TaskName $taskName -Confirm:$false }
    Write-Output 'Automatic updates are disabled. The Codex plugin and user CAD files were not removed.'
}
