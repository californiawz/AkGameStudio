$ErrorActionPreference = 'Stop'

$root = Split-Path -Parent $PSScriptRoot
$requiredFiles = @(
    'README.md',
    'studio.json',
    '.studio/constitution.md',
    '.studio/agents/roster.json',
    '.studio/gates/gates.json',
    '.studio/templates/task.yaml',
    '.studio/templates/skill.md',
    '.studio/templates/evidence-manifest.yaml',
    'docs/platform-architecture.md',
    'docs/decisions/ADR-0001-platform-baseline.md',
    'docs/backend-boundaries.md',
    'roadmap/first-90-days.md',
    'Unreal/AkGameStudio.uproject',
    'Unreal/Source/AkGameStudio.Target.cs',
    'Unreal/Source/AkGameStudioEditor.Target.cs',
    'Unreal/Source/AkGameStudioClient.Target.cs',
    'Unreal/Source/AkGameStudioServer.Target.cs',
    'Unreal/Source/AkCreatorClient.Target.cs',
    'Unreal/Plugins/AkGame/AkGame.uplugin',
    'tools/Test-UnrealEnvironment.ps1',
    'tools/Generate-UnrealProjectFiles.ps1',
    'tools/Build-Unreal.ps1'
)

$missing = @()
foreach ($relativePath in $requiredFiles) {
    $absolutePath = Join-Path $root $relativePath
    if (-not (Test-Path -LiteralPath $absolutePath -PathType Leaf)) {
        $missing += $relativePath
    }
}

if ($missing.Count -gt 0) {
    throw "Missing required files: $($missing -join ', ')"
}

$studio = Get-Content -LiteralPath (Join-Path $root 'studio.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$roster = Get-Content -LiteralPath (Join-Path $root '.studio/agents/roster.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$gates = Get-Content -LiteralPath (Join-Path $root '.studio/gates/gates.json') -Raw -Encoding UTF8 | ConvertFrom-Json

if ($studio.studio.name -ne 'AkGameStudio') {
    throw 'studio.json has an unexpected studio name.'
}

$agentIds = @($roster.agents | ForEach-Object { $_.id })
if ($agentIds.Count -ne (@($agentIds | Select-Object -Unique)).Count) {
    throw 'Agent IDs must be unique.'
}

$requiredAgentGroups = @('orchestration', 'pm', 'execution', 'verification')
foreach ($group in $requiredAgentGroups) {
    if (-not ($roster.agents | Where-Object { $_.group -eq $group })) {
        throw "Missing agent group: $group"
    }
}

$gateIds = @($gates.gates | ForEach-Object { $_.id })
foreach ($requiredGate in @('G0-intake', 'G3-unreal-build', 'G4-ugc', 'G5-platform', 'G7-release')) {
    if ($requiredGate -notin $gateIds) {
        throw "Missing required gate: $requiredGate"
    }
}

if ($studio.studio.engine.version -ne '5.8.1-release' -or -not $studio.studio.engine.verified) {
    throw 'The verified Unreal Engine baseline is missing or unexpected.'
}

$uproject = Get-Content -LiteralPath (Join-Path $root 'Unreal/AkGameStudio.uproject') -Raw -Encoding UTF8 | ConvertFrom-Json
$plugin = Get-Content -LiteralPath (Join-Path $root 'Unreal/Plugins/AkGame/AkGame.uplugin') -Raw -Encoding UTF8 | ConvertFrom-Json
$moduleNames = @($plugin.Modules | ForEach-Object { $_.Name })
foreach ($requiredModule in @('AkCore', 'AkUGCManifest', 'AkUGCRuntime', 'AkUGCValidation', 'AkCreator', 'AkOnline', 'AkPlatform')) {
    if ($requiredModule -notin $moduleNames) {
        throw "Missing Unreal plugin module: $requiredModule"
    }
}
if ($uproject.Plugins.Name -notcontains 'AkGame') {
    throw 'AkGame plugin is not enabled in the Unreal project.'
}

Write-Host 'AkGameStudio control layer validation: PASS'
Write-Host "Agents: $($agentIds.Count); Gates: $($gateIds.Count); Engine version: $($studio.studio.engine.version)"
