[CmdletBinding(SupportsShouldProcess = $true)]
param([string]$CodexPath)
$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'Common.ps1')
$executable = Resolve-DuhalCodex -CodexPath $CodexPath
if (-not $PSCmdlet.ShouldProcess('DUHAL PCB LED plugin', 'Fetch its GitHub marketplace and refresh the installed plugin')) { return }
Initialize-DuhalGit
$root = Get-DuhalInstallRoot
New-Item -ItemType Directory -Path $root -Force | Out-Null
$statusPath = Join-Path $root 'update-status.json'
try {
    $upgrade = Invoke-DuhalCodex -Executable $executable -Arguments @('plugin','marketplace','upgrade',$script:DuhalMarketplace,'--json')
    $install = Invoke-DuhalCodex -Executable $executable -Arguments @('plugin','add',"$script:DuhalPlugin@$script:DuhalMarketplace",'--json')
    $status = [ordered]@{ success = $true; checkedAtUtc = [DateTime]::UtcNow.ToString('o'); marketplace = $script:DuhalMarketplace; plugin = $script:DuhalPlugin; marketplaceResult = $upgrade; installResult = $install }
    $status | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $statusPath -Encoding UTF8
    Write-Output 'DUHAL PCB LED was refreshed successfully. Use a new chat or refresh skills to load the installed instructions.'
} catch {
    [ordered]@{ success = $false; checkedAtUtc = [DateTime]::UtcNow.ToString('o'); error = $_.Exception.Message } | ConvertTo-Json | Set-Content -LiteralPath $statusPath -Encoding UTF8
    throw
}
