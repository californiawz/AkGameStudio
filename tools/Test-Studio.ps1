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
    '.codebuddy/skills/akgamestudio-orchestrator/SKILL.md',
    '.codebuddy/skills/akgamestudio-orchestrator/scripts/plan_task.py',
    '.codebuddy/skills/akgamestudio-orchestrator/scripts/test_plan_task.py',
    '.codebuddy/skills/akgamestudio-orchestrator/references/routing.md',
    '.codebuddy/skills/akgamestudio-orchestrator/assets/request.example.json'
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

if ($studio.studio.productMode -ne 'Game Agent Studio') {
    throw 'studio.json is not configured as a Game Agent Studio.'
}
if ($studio.projectContext.engine.version -ne '5.8.1-release') {
    throw 'The Unreal Engine project context is missing or unexpected.'
}
if ($studio.projectContext.targets.mobile -notcontains 'Android' -or $studio.projectContext.targets.mobile -notcontains 'iOS') {
    throw 'Android and iOS must both be present in the target project context.'
}

$skillPath = Join-Path $root '.codebuddy/skills/akgamestudio-orchestrator/SKILL.md'
$skillContent = Get-Content -LiteralPath $skillPath -Raw -Encoding UTF8
if ($skillContent -match '\[TODO') {
    throw 'The Orchestrator Skill still contains TODO placeholders.'
}
if ($skillContent -notmatch '(?m)^name: akgamestudio-orchestrator\r?$') {
    throw 'The Orchestrator Skill metadata is missing or unexpected.'
}

Write-Host 'AkGameStudio control layer validation: PASS'
Write-Host "Agents: $($agentIds.Count); Gates: $($gateIds.Count); Context engine: $($studio.projectContext.engine.version)"
