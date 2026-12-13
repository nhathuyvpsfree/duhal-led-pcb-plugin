Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$script:DuhalMarketplace = 'duhal-pcb'
$script:DuhalPlugin = 'duhal-led-pcb'
$script:DuhalRepository = 'https://github.com/nhathuyvpsfree/duhal-led-pcb-plugin.git'

function Resolve-DuhalCodex {
    param([string]$CodexPath)
    if ($CodexPath) {
        $resolved = (Resolve-Path -LiteralPath $CodexPath -ErrorAction Stop).Path
        if (-not (Test-Path -LiteralPath $resolved -PathType Leaf)) { throw 'CodexPath is not a file.' }
        return $resolved
    }
    $command = Get-Command codex.exe -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($command) { return $command.Source }
    $packages = @(Get-AppxPackage -Name 'OpenAI.Codex*' -ErrorAction SilentlyContinue | Sort-Object Version -Descending)
    foreach ($package in $packages) {
        foreach ($relative in @('app\resources\codex.exe', 'resources\codex.exe')) {
            $candidate = Join-Path $package.InstallLocation $relative
            if (Test-Path -LiteralPath $candidate -PathType Leaf) { return $candidate }
        }
    }
    throw 'Codex CLI was not found. Install/update Codex Desktop, or pass -CodexPath with its codex.exe path.'
}

function Invoke-DuhalCodex {
    param([string]$Executable, [string[]]$Arguments)
    $lines = @(& $Executable @Arguments 2>&1 | ForEach-Object { "$_" })
    $exitCode = $LASTEXITCODE
    if ($exitCode -ne 0) { throw "Codex command failed ($exitCode): $($Arguments -join ' ')`n$($lines -join "`n")" }
    return ($lines -join "`n")
}

function Initialize-DuhalGit {
    if (Get-Command git.exe -CommandType Application -ErrorAction SilentlyContinue) { return }
    foreach ($package in @(Get-AppxPackage -Name 'OpenAI.CodexPrimaryRuntime*' -ErrorAction SilentlyContinue | Sort-Object Version -Descending)) {
        $gitPath = Join-Path $package.InstallLocation 'dependencies\native\git\cmd\git.exe'
        if (Test-Path -LiteralPath $gitPath -PathType Leaf) {
            $env:PATH = (Split-Path -Parent $gitPath) + ';' + $env:PATH
            return
        }
    }
    throw 'Git is required for GitHub marketplace updates. Install Git for Windows, then run this script again.'
}

function Get-DuhalInstallRoot {
    if (-not $env:LOCALAPPDATA) { throw 'LOCALAPPDATA is unavailable. These scripts require Windows.' }
    return (Join-Path $env:LOCALAPPDATA 'DUHAL\LedPcbPlugin')
}

function Get-DuhalUpdateTaskName {
    $sid = [System.Security.Principal.WindowsIdentity]::GetCurrent().User.Value
    return "DUHAL-LED-PCB-Update-$sid"
}

function New-DuhalUpdateTaskDefinition {
    param([Parameter(Mandatory = $true)][string]$UpdateScript)
    $identity = [System.Security.Principal.WindowsIdentity]::GetCurrent().Name
    $psExecutable = Join-Path $env:SystemRoot 'System32\WindowsPowerShell\v1.0\powershell.exe'
    $arguments = '-NoProfile -NonInteractive -WindowStyle Hidden -ExecutionPolicy Bypass -File "{0}"' -f $UpdateScript
    $action = New-ScheduledTaskAction -Execute $psExecutable -Argument $arguments
    $daily = New-ScheduledTaskTrigger -Daily -At '09:00'
    $logon = New-ScheduledTaskTrigger -AtLogOn -User $identity
    $principal = New-ScheduledTaskPrincipal -UserId $identity -LogonType Interactive -RunLevel Limited
    $settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Minutes 5)
    return (New-ScheduledTask -Action $action -Trigger @($daily,$logon) -Principal $principal -Settings $settings -Description 'Update only the DUHAL PCB LED Codex plugin; daily and at user sign-in.')
}
