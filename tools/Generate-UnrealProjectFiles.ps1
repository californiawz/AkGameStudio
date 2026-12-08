$ErrorActionPreference = 'Stop'

$root = Split-Path -Parent $PSScriptRoot
$studio = Get-Content -LiteralPath (Join-Path $root 'studio.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$engineRoot = $studio.studio.engine.sourcePath
$generator = Join-Path $engineRoot 'Engine\Build\BatchFiles\GenerateProjectFiles.bat'
$uproject = Join-Path $root 'Unreal\AkGameStudio.uproject'

if (-not (Test-Path -LiteralPath $generator -PathType Leaf)) {
    throw "GenerateProjectFiles.bat not found: $generator"
}
if (-not (Test-Path -LiteralPath $uproject -PathType Leaf)) {
    throw "Unreal project not found: $uproject"
}

& $generator "-Project=$uproject" -Game -Engine
if ($LASTEXITCODE -ne 0) {
    throw "Project file generation failed with exit code $LASTEXITCODE."
}
