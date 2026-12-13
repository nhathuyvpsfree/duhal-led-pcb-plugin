[CmdletBinding(SupportsShouldProcess = $true)]
param([switch]$AutoUpdate, [string]$CodexPath)
$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'Common.ps1')
$executable = Resolve-DuhalCodex -CodexPath $CodexPath
if (-not $PSCmdlet.ShouldProcess('Current-user Codex plugins', 'Install DUHAL PCB LED from its public GitHub marketplace')) { return }
Initialize-DuhalGit

Write-Host 'Adding the DUHAL marketplace...'
Invoke-DuhalCodex -Executable $executable -Arguments @('plugin','marketplace','add',$script:DuhalRepository,'--ref','main','--json') | Write-Output
Write-Host 'Installing DUHAL PCB LED...'
Invoke-DuhalCodex -Executable $executable -Arguments @('plugin','add',"$script:DuhalPlugin@$script:DuhalMarketplace",'--json') | Write-Output

$installRoot = Get-DuhalInstallRoot
$scriptRoot = Join-Path $installRoot 'scripts'
New-Item -ItemType Directory -Path $scriptRoot -Force | Out-Null
foreach ($name in @('Common.ps1','Update.ps1','Remove-AutoUpdate.ps1')) {
    Copy-Item -LiteralPath (Join-Path $PSScriptRoot $name) -Destination (Join-Path $scriptRoot $name) -Force
}

if ($AutoUpdate) {
    $taskName = Get-DuhalUpdateTaskName
    $updateScript = Join-Path $scriptRoot 'Update.ps1'
    $definition = New-DuhalUpdateTaskDefinition -UpdateScript $updateScript
    Register-ScheduledTask -TaskName $taskName -InputObject $definition -Force | Out-Null
    Write-Host "Automatic updates enabled: $taskName"
} else {
    Write-Host 'Automatic updates are off. Re-run Install.ps1 -AutoUpdate to enable them.'
}
Write-Host 'Installation finished. Open a new Codex Desktop chat and select the DUHAL PCB LED skill.'
Write-Host "Manual update: powershell -ExecutionPolicy Bypass -File `"$scriptRoot\Update.ps1`""
