#!/usr/bin/env python3

import json
import os
import tempfile
import unittest
from pathlib import Path

from plan_task import build_plan


class PlanTaskTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        configured_root = os.environ.get("AKGAMESTUDIO_ROOT")
        if configured_root:
            cls.studio_root = Path(configured_root).resolve()
            return

        for parent in Path(__file__).resolve().parents:
            if (parent / "studio.json").is_file() and (parent / ".studio").is_dir():
                cls.studio_root = parent
                return

        raise RuntimeError("Set AKGAMESTUDIO_ROOT to the AkGameStudio repository path.")

    def request(self, **overrides):
        request = {
            "id": "AKGS-0001",
            "title": "竞技场计分",
            "goal": "由专用服务器维护竞技场得分",
            "playerValue": "玩家获得一致且可验证的比赛结果",
            "productRepository": str(Path(tempfile.gettempdir()) / "akgame-product"),
            "riskLevel": "R1",
            "categories": ["gameplay"],
            "targetPlatforms": ["PC"],
            "acceptanceScenarios": [
                {"given": "对局进行中", "when": "玩家完成击败", "then": "服务端增加一分"}
            ],
            "outOfScope": ["资产交易"],
        }
        request.update(overrides)
        return request

    def test_gameplay_routes_to_independent_verification(self):
        plan = build_plan(self.studio_root, self.request())
        self.assertEqual(plan["risk"]["effective"], "R1")
        self.assertIn("exec-gameplay", plan["orchestration"]["executors"])
        self.assertIn("verify-gameplay", plan["orchestration"]["verifiers"])
        self.assertIn("verify-build", plan["orchestration"]["verifiers"])
        self.assertIn("G6-human-playtest", plan["requiredGates"])
        self.assertTrue(plan["boundaries"]["executorCannotSelfApprove"])

    def test_mobile_ugc_elevates_risk_and_requires_device_evidence(self):
        plan = build_plan(
            self.studio_root,
            self.request(
                categories=["ugc-framework", "mobile"],
                targetPlatforms=["PC", "Android", "iOS"],
            ),
        )
        self.assertEqual(plan["risk"]["effective"], "R2")
        self.assertIn("verify-architecture", plan["orchestration"]["verifiers"])
        self.assertIn("verify-platform", plan["orchestration"]["verifiers"])
        self.assertIn("G4-ugc", plan["requiredGates"])
        self.assertIn("G5-platform", plan["requiredGates"])
        self.assertEqual(plan["requiredGates"], sorted(plan["requiredGates"]))
        self.assertTrue(plan["evidence"]["realDeviceMatrix"])
        self.assertIn("human-tech-lead", plan["orchestration"]["humanApprovers"])

    def test_release_requires_r3_and_named_release_approval(self):
        plan = build_plan(
            self.studio_root,
            self.request(categories=["build"], release=True),
        )
        self.assertEqual(plan["risk"]["effective"], "R3")
        self.assertIn("G7-release", plan["requiredGates"])
        self.assertIn("verify-release", plan["orchestration"]["verifiers"])
        self.assertIn("human-release-owner", plan["orchestration"]["humanApprovers"])
        self.assertTrue(plan["evidence"]["artifactHashes"])

    def test_unknown_category_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Unsupported categories"):
            build_plan(self.studio_root, self.request(categories=["unknown"]))

    def test_studio_repository_cannot_be_product_repository(self):
        with self.assertRaisesRegex(ValueError, "must be separate"):
            build_plan(
                self.studio_root,
                self.request(productRepository=str(self.studio_root)),
            )


if __name__ == "__main__":
    unittest.main()
