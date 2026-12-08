param(
    [ValidateSet('Editor', 'Client', 'Server', 'Creator')]
    [string]$Target = 'Editor',

    [ValidateSet('Win64', 'Android', 'IOS')]
    [string]$Platform = 'Win64',

    [ValidateSet('Debug', 'DebugGame', 'Development', 'Shipping', 'Test')]
    [string]$Configuration = 'Development'
)

$ErrorActionPreference = 'Stop'

if (($Target -eq 'Editor' -or $Target -eq 'Server' -or $Target -eq 'Creator') -and $Platform -ne 'Win64') {
    throw "$Target currently supports Win64 only. Use Target=Client for Android or IOS."
}

$targetNames = @{
    Editor = 'AkGameStudioEditor'
    Client = 'AkGameStudioClient'
    Server = 'AkGameStudioServer'
    Creator = 'AkCreatorClient'
}

$root = Split-Path -Parent $PSScriptRoot
$studio = Get-Content -LiteralPath (Join-Path $root 'studio.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$engineRoot = $studio.studio.engine.sourcePath
$buildScript = Join-Path $engineRoot 'Engine\Build\BatchFiles\Build.bat'
$uproject = Join-Path $root 'Unreal\AkGameStudio.uproject'

if (-not (Test-Path -LiteralPath $buildScript -PathType Leaf)) {
    throw "Build.bat not found: $buildScript"
}

$arguments = @(
    $targetNames[$Target],
    $Platform,
    $Configuration,
    "-Project=$uproject",
    '-WaitMutex',
    '-NoHotReloadFromIDE'
)

& $buildScript @arguments
if ($LASTEXITCODE -ne 0) {
    throw "Unreal build failed with exit code $LASTEXITCODE."
}
