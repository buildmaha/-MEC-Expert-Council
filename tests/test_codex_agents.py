import json
import re
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AGENTS_DIR = ROOT / ".codex" / "agents"
PROFILES_DIR = ROOT / ".agents" / "skills" / "mec-expert-council" / "agents"
CONTRACT = ROOT / ".agents" / "skills" / "mec-expert-council" / "references" / "output-contract.json"

EXPECTED = {
    "executive_strategy", "quality_accreditation", "patient_safety",
    "clinical_operations", "epidemiology", "biostatistics",
    "kpi_performance", "data_engineering", "health_informatics",
    "human_factors", "change_leadership", "patient_equity",
}
REQUIRED_KEYS = {
    "profile_id", "perspective", "decision_relevance", "evidence_reviewed",
    "findings", "unknowns_and_assumptions", "risks_and_counterarguments",
    "recommendation", "what_would_change_this_view", "confidence",
    "confidence_rationale",
}


class CodexAgentConfigurationTests(unittest.TestCase):
    def test_all_twelve_agent_definitions_exist_and_parse(self):
        files = sorted(AGENTS_DIR.glob("*.toml"))
        self.assertEqual({p.stem for p in files}, EXPECTED)
        for path in files:
            with self.subTest(agent=path.stem):
                data = tomllib.loads(path.read_text(encoding="utf-8"))
                self.assertTrue(data.get("name"))
                self.assertTrue(data.get("description"))
                instructions = data.get("developer_instructions", "")
                self.assertTrue(instructions)
                self.assertIn("output-contract.json", instructions)
                for key in REQUIRED_KEYS:
                    self.assertIn(key, instructions)
                match = re.search(r"at (\\.agents/skills/mec-expert-council/agents/[^ ]+\\.md)", instructions)
                self.assertIsNotNone(match)
                profile_path = match.group(1)
                self.assertTrue((ROOT / profile_path).is_file(), profile_path)

    def test_shared_contract_and_codex_config(self):
        contract = json.loads(CONTRACT.read_text(encoding="utf-8"))
        self.assertEqual(set(contract["required_fields"]), REQUIRED_KEYS)
        config = tomllib.loads((ROOT / ".codex" / "config.toml").read_text(encoding="utf-8"))
        self.assertTrue(config["agents"]["enabled"])
        self.assertEqual(config["agents"]["max_concurrent_threads_per_session"], 6)


if __name__ == "__main__":
    unittest.main()
