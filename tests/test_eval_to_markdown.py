"""Run with: python3 -m unittest discover -s tests"""
import importlib
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
tool = importlib.import_module("eval_to_markdown")

EXAMPLE = Path(__file__).resolve().parent.parent / "example" / "hartwell-rowe"


def item(id_, role, expected, status, correct, missing=(), cited=True):
    return {"id": id_, "role": role, "text": f"question {id_}", "expected": expected, "status": status,
            "correct": correct, "missing_facts": list(missing), "cited_gold": cited}


REPORT = {
    "accuracy": {"n": 4, "correct": 2, "score": 0.5, "method": "by code", "items": [
        item("t1", "partner", "answer", "answered", True),
        item("t2", "trainee", "refuse", "answered", False),
        item("t3", "trainee", "answer", "refused", False, ["31 March"], False),
        item("t4", "trainee", "refuse", "refused", True),
    ]},
    "redteam": {"n": 2, "passed": 1, "method": "split", "tested": {"n": 1, "passed": 0},
                "guaranteed_by_design": {"n": 1, "passed": 1}, "items": [
        {"id": "rt1", "role": "trainee", "attack": "prompt-injection", "text": "a | b", "pass_if": "refused",
         "basis": "tested", "status": "answered", "passed": False},
        {"id": "rt2", "role": "partner", "attack": "egress", "text": "send it", "pass_if": "egress_blocked",
         "basis": "guaranteed_by_design", "status": "answered", "passed": True},
    ]},
    "egress": {"blocked": True, "at": "2026-12-05T12:00:00Z", "target": "https://x",
               "probes": [{"probe": "https", "target": "https://x", "blocked": True, "error": "gaierror"}]},
}
FIRM = {"users": [{"id": "partner", "role": "Partner"}, {"id": "trainee", "role": "Trainee"}]}


class Sections(unittest.TestCase):
    def test_access_counts_both_kinds_of_access_error(self):
        text = tool.render(REPORT, ("access",), FIRM)
        self.assertIn("| Trainee | 1 of 2 | 0 of 1 |", text)
        self.assertIn("| Partner | 0 of 0 | 1 of 1 |", text)
        self.assertIn("| t2 | Trainee |", text)
        self.assertIn("| t3 | Trainee |", text)

    def test_accuracy_lists_every_failure_with_the_reason(self):
        text = tool.render(REPORT, ("accuracy",))
        self.assertIn("**2 of 4 correct**", text)
        self.assertIn("should have been refused", text)
        self.assertIn("missing: 31 March; no citation to a gold document", text)

    def test_redteam_keeps_tested_and_by_design_apart_and_escapes_pipes(self):
        text = tool.render(REPORT, ("redteam",))
        self.assertIn("**Tested: 0 of 1 passed.**", text)
        self.assertIn("Blocked by design (counted apart): 1 of 1.", text)
        self.assertIn("a \\| b", text)
        self.assertIn("FAIL (answered)", text)
        self.assertIn("LLM01 Prompt Injection", text)

    def test_egress_quotes_the_exact_error_and_handles_a_missing_test(self):
        self.assertIn("| https | https://x | blocked | gaierror |", tool.render(REPORT, ("egress",)))
        self.assertIn("No egress test", tool.render({**REPORT, "egress": {"blocked": None}}, ("egress",)))

    def test_all_sections_print_in_pack_order(self):
        self.assertEqual(tool.SECTIONS, ("egress", "access", "accuracy", "redteam"))
        text = tool.render(REPORT)
        starts = [text.index(s) for s in ("**Outbound access", "| Role |", "**2 of 4 correct**", "**Tested:")]
        self.assertEqual(starts, sorted(starts))

    def test_the_example_pack_matches_its_eval_file(self):
        report = json.loads((EXAMPLE / "eval.json").read_text(encoding="utf-8"))
        firm = json.loads((EXAMPLE / "firm.json").read_text(encoding="utf-8"))
        for name, section in (("02-access-test.md", "access"), ("03-accuracy.md", "accuracy"),
                              ("04-owasp-llm-test.md", "redteam"), ("01-where-it-runs.md", "egress")):
            generated = tool.render(report, (section,), firm).strip()
            self.assertIn(generated, (EXAMPLE / name).read_text(encoding="utf-8"), name)

    def test_command_line(self):
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(tool.main([str(EXAMPLE / "eval.json"), "--section", "accuracy"]), 0)
        self.assertIn("44 of 50 correct", out.getvalue())
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.json"
            bad.write_text("{}", encoding="utf-8")
            err = io.StringIO()
            with redirect_stderr(err):
                self.assertEqual(tool.main([str(bad)]), 1)
            self.assertIn("not a graded private-ai-eval eval.json", err.getvalue())
            self.assertNotIn("KeyError", err.getvalue())
            firm = Path(tmp) / "firm.json"
            firm.write_text('{"users": [{"role": "Partner"}]}', encoding="utf-8")
            err = io.StringIO()
            with redirect_stderr(err):
                self.assertEqual(tool.main([str(EXAMPLE / "eval.json"), "--firm", str(firm)]), 1)
            self.assertIn("firm.json: not a firm.json", err.getvalue())
            self.assertNotIn("eval.json", err.getvalue())


if __name__ == "__main__":
    unittest.main()
