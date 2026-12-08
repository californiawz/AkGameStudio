$ErrorActionPreference = 'Stop'

$root = Split-Path -Parent $PSScriptRoot
$studio = Get-Content -LiteralPath (Join-Path $root 'studio.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$engineRoot = $studio.studio.engine.sourcePath
$versionPath = Join-Path $engineRoot 'Engine\Build\Build.version'
$buildPath = Join-Path $engineRoot 'Engine\Build\BatchFiles\Build.bat'
$uatPath = Join-Path $engineRoot 'Engine\Build\BatchFiles\RunUAT.bat'
$projectPath = Join-Path $root 'Unreal\AkGameStudio.uproject'

foreach ($path in @($versionPath, $buildPath, $uatPath, $projectPath)) {
    if (-not (Test-Path -LiteralPath $path -PathType Leaf)) {
        throw "Required Unreal file not found: $path"
    }
}

$version = Get-Content -LiteralPath $versionPath -Raw -Encoding UTF8 | ConvertFrom-Json
$actualVersion = "$($version.MajorVersion).$($version.MinorVersion).$($version.PatchVersion)-release"
if ($actualVersion -ne $studio.studio.engine.version) {
    throw "Engine version mismatch. Expected $($studio.studio.engine.version), found $actualVersion."
}

$project = Get-Content -LiteralPath $projectPath -Raw -Encoding UTF8 | ConvertFrom-Json
if ($project.Modules.Name -notcontains 'AkGameStudio') {
    throw 'AkGameStudio runtime module is missing from the project descriptor.'
}

Write-Host 'AkGameStudio Unreal environment validation: PASS'
Write-Host "Engine: $actualVersion"
Write-Host "Project: $projectPath"
