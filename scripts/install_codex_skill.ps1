param(
    [string]$DestinationRoot = "$env:USERPROFILE\.codex\skills"
)

$ErrorActionPreference = "Stop"

$packageRoot = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$source = Join-Path $packageRoot "codex-skill"
$target = Join-Path $DestinationRoot "dvm-guided-simulink-engineer"

if (!(Test-Path -LiteralPath $source)) {
    throw "Cannot find codex-skill source: $source"
}

if (!(Test-Path -LiteralPath $DestinationRoot)) {
    New-Item -ItemType Directory -Force -Path $DestinationRoot | Out-Null
}

if (!(Test-Path -LiteralPath $target)) {
    New-Item -ItemType Directory -Force -Path $target | Out-Null
}

Copy-Item -LiteralPath (Join-Path $source "*") -Destination $target -Recurse -Force

Write-Host "Installed dvm-guided-simulink-engineer to $target"
Write-Host "Restart Codex to refresh the skill list."
