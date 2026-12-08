#!/usr/bin/env python3

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

RISK_ORDER = {"R0": 0, "R1": 1, "R2": 2, "R3": 3}

CATEGORY_ROUTES = {
    "unreal-runtime": {
        "executor": "exec-unreal-runtime",
        "verifiers": ["verify-architecture"],
        "gates": ["G2-source", "G3-unreal-build"],
        "minimumRisk": "R2",
    },
    "ugc-framework": {
        "executor": "exec-ugc-framework",
        "verifiers": ["verify-architecture"],
        "gates": ["G2-source", "G3-unreal-build", "G4-ugc"],
        "minimumRisk": "R2",
    },
    "creator-tools": {
        "executor": "exec-creator-tools",
        "verifiers": ["verify-gameplay"],
        "gates": ["G2-source", "G3-unreal-build", "G4-ugc", "G6-human-playtest"],
        "minimumRisk": "R2",
    },
    "gameplay": {
        "executor": "exec-gameplay",
        "verifiers": ["verify-gameplay"],
        "gates": ["G2-source", "G3-unreal-build", "G6-human-playtest"],
        "minimumRisk": "R1",
    },
    "online": {
        "executor": "exec-online",
        "verifiers": ["verify-architecture"],
        "gates": ["G2-source", "G3-unreal-build"],
        "minimumRisk": "R2",
    },
    "mobile": {
        "executor": "exec-mobile",
        "verifiers": ["verify-platform"],
        "gates": ["G2-source", "G3-unreal-build", "G5-platform"],
        "minimumRisk": "R2",
    },
    "build": {
        "executor": "exec-build",
        "verifiers": ["verify-build"],
        "gates": ["G2-source", "G3-unreal-build"],
        "minimumRisk": "R1",
    },
    "content": {
        "executor": "exec-content",
        "verifiers": ["verify-gameplay"],
        "gates": ["G2-source", "G3-unreal-build", "G4-ugc", "G6-human-playtest"],
        "minimumRisk": "R1",
    },
    "release": {
        "executor": "exec-build",
        "verifiers": ["verify-release"],
        "gates": ["G2-source", "G3-unreal-build", "G7-release"],
        "minimumRisk": "R3",
    },
}

REQUIRED_REQUEST_FIELDS = (
    "id",
    "title",
    "goal",
    "playerValue",
    "productRepository",
    "riskLevel",
    "categories",
    "targetPlatforms",
    "acceptanceScenarios",
)


def load_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8-sig") as handle:
        return json.load(handle)


def unique(values):
    return list(dict.fromkeys(values))


def higher_risk(left: str, right: str) -> str:
    return left if RISK_ORDER[left] >= RISK_ORDER[right] else right


def validate_request(request: dict, studio_root: Path) -> None:
    missing = [field for field in REQUIRED_REQUEST_FIELDS if not request.get(field)]
    if missing:
        raise ValueError(f"Missing required request fields: {', '.join(missing)}")

    if request["riskLevel"] not in RISK_ORDER:
        raise ValueError(f"Unsupported risk level: {request['riskLevel']}")

    unknown_categories = sorted(set(request["categories"]) - set(CATEGORY_ROUTES))
    if unknown_categories:
        raise ValueError(f"Unsupported categories: {', '.join(unknown_categories)}")

    supported_platforms = {"PC", "Android", "iOS"}
    unknown_platforms = sorted(set(request["targetPlatforms"]) - supported_platforms)
    if unknown_platforms:
        raise ValueError(f"Unsupported target platforms: {', '.join(unknown_platforms)}")

    product_repository = Path(request["productRepository"]).expanduser().resolve(strict=False)
    if product_repository == studio_root.resolve():
        raise ValueError("The product repository must be separate from the Agent Studio repository.")


def compute_effective_risk(request: dict) -> tuple[str, list[str]]:
    effective_risk = request["riskLevel"]
    reasons = []

    for category in request["categories"]:
        minimum_risk = CATEGORY_ROUTES[category]["minimumRisk"]
        elevated = higher_risk(effective_risk, minimum_risk)
        if elevated != effective_risk:
            reasons.append(f"{category} requires at least {minimum_risk}")
            effective_risk = elevated

    if any(platform in {"Android", "iOS"} for platform in request["targetPlatforms"]):
        elevated = higher_risk(effective_risk, "R2")
        if elevated != effective_risk:
            reasons.append("real-device mobile validation requires at least R2")
            effective_risk = elevated

    return effective_risk, reasons


def build_plan(studio_root: Path, request: dict) -> dict:
    studio = load_json(studio_root / "studio.json")
    roster = load_json(studio_root / ".studio" / "agents" / "roster.json")
    gate_config = load_json(studio_root / ".studio" / "gates" / "gates.json")

    validate_request(request, studio_root)
    effective_risk, risk_reasons = compute_effective_risk(request)

    agent_ids = {agent["id"] for agent in roster["agents"]}
    gate_ids = {gate["id"] for gate in gate_config["gates"]}

    executors = []
    verifiers = ["verify-requirements", "verify-build"]
    gates = ["G0-intake", "G1-plan"]
    pms = ["pm-product", "pm-technical"]

    if set(request["categories"]) & {"ugc-framework", "creator-tools", "content"}:
        pms.append("pm-content")

    for category in request["categories"]:
        route = CATEGORY_ROUTES[category]
        executors.append(route["executor"])
        verifiers.extend(route["verifiers"])
        gates.extend(route["gates"])

    if any(platform in {"Android", "iOS"} for platform in request["targetPlatforms"]):
        verifiers.append("verify-platform")
        gates.append("G5-platform")

    if request.get("release", False):
        verifiers.append("verify-release")
        gates.append("G7-release")
        effective_risk, release_reasons = compute_effective_risk(
            {**request, "categories": unique(request["categories"] + ["release"])}
        )
        risk_reasons.extend(release_reasons)

    executors = unique(executors)
    verifiers = unique(verifiers)
    gate_order = {gate["id"]: index for index, gate in enumerate(gate_config["gates"])}
    gates = sorted(unique(gates), key=gate_order.get)
    pms = unique(pms)

    unknown_agents = sorted((set(executors) | set(verifiers) | set(pms) | {"chief-of-staff"}) - agent_ids)
    if unknown_agents:
        raise ValueError(f"Roster is missing required agents: {', '.join(unknown_agents)}")

    unknown_gates = sorted(set(gates) - gate_ids)
    if unknown_gates:
        raise ValueError(f"Gate configuration is missing: {', '.join(unknown_gates)}")

    approvers = []
    if effective_risk in {"R2", "R3"}:
        approvers.append("human-tech-lead")
    if "G6-human-playtest" in gates:
        approvers.append("human-game-director")
    if effective_risk == "R3" or "G7-release" in gates:
        approvers.append("human-release-owner")

    configured_parallelism = studio["operatingLimits"]["initialMaxParallelExecutors"]
    requested_parallelism = request.get("maxParallelAgents", configured_parallelism)
    max_parallelism = max(1, min(requested_parallelism, configured_parallelism, len(executors)))

    phases = [
        {"name": "intake", "owners": ["chief-of-staff"], "gates": ["G0-intake"]},
        {"name": "planning", "owners": pms, "gates": ["G1-plan"]},
        {"name": "implementation", "owners": executors, "gates": [gate for gate in gates if gate == "G2-source"]},
        {
            "name": "independent-verification",
            "owners": verifiers,
            "gates": [gate for gate in gates if gate not in {"G0-intake", "G1-plan", "G2-source", "G7-release"}],
        },
    ]
    if approvers:
        phases.append({"name": "human-review", "owners": approvers, "gates": [gate for gate in gates if gate == "G6-human-playtest"]})
    if "G7-release" in gates:
        phases.append({"name": "release", "owners": ["verify-release", "human-release-owner"], "gates": ["G7-release"]})

    return {
        "task": {
            "id": request["id"],
            "title": request["title"],
            "goal": request["goal"],
            "playerValue": request["playerValue"],
            "productRepository": request["productRepository"],
            "targetPlatforms": request["targetPlatforms"],
            "acceptanceScenarios": request["acceptanceScenarios"],
        },
        "risk": {
            "requested": request["riskLevel"],
            "effective": effective_risk,
            "elevationReasons": unique(risk_reasons),
        },
        "orchestration": {
            "coordinator": "chief-of-staff",
            "pms": pms,
            "executors": executors,
            "verifiers": verifiers,
            "humanApprovers": unique(approvers),
            "maxParallelExecutors": max_parallelism,
            "maxImplementationRounds": studio["operatingLimits"]["maxImplementationRoundsBeforeEscalation"],
            "phases": phases,
        },
        "requiredGates": gates,
        "evidence": {
            "acceptanceToEvidenceMapping": True,
            "sourceRevision": True,
            "commandsAndExitCodes": True,
            "logs": True,
            "artifactHashes": "G7-release" in gates,
            "realDeviceMatrix": "G5-platform" in gates,
            "humanPlaytest": "G6-human-playtest" in gates,
            "knownRisks": True,
            "rollbackProcedure": True,
        },
        "boundaries": {
            "studioRepositoryReadOnlyDuringProductImplementation": True,
            "writeRepository": request["productRepository"],
            "executorCannotSelfApprove": True,
            "verifiersDefaultToReadOnly": True,
            "verbalClaimIsEvidence": False,
        },
        "projectContext": studio["projectContext"],
    }


def parse_args():
    parser = argparse.ArgumentParser(description="Create a deterministic AkGameStudio orchestration plan.")
    parser.add_argument("--studio-root", required=True, type=Path)
    parser.add_argument("--request", required=True, type=Path)
    parser.add_argument("--output", type=Path)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        studio_root = args.studio_root.resolve()
        request = load_json(args.request.resolve())
        plan = build_plan(studio_root, request)
        payload = json.dumps(plan, ensure_ascii=False, indent=2) + "\n"
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(payload, encoding="utf-8")
        else:
            sys.stdout.write(payload)
        return 0
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as error:
        sys.stderr.write(f"AkGameStudio planning failed: {error}\n")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
