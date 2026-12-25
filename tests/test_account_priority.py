import csv
import importlib.util
import tempfile
import unittest
from pathlib import Path

MODULE = Path(__file__).resolve().parents[1] / "scripts" / "account_priority.py"
spec = importlib.util.spec_from_file_location("account_priority", MODULE)
scoring = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scoring)


def signal(status):
    return {"status": status, "evidence": "Synthetic test evidence"}


class AccountPriorityTests(unittest.TestCase):
    def test_unknown_is_not_confirmed(self):
        result = scoring.score_account({"account": "A", "signals": {}})
        self.assertEqual((result["score_min"], result["score_max"], result["evidence_coverage_pct"]), (0, 100, 0))
        self.assertEqual(result["priority"], "Research required")

    def test_high_priority(self):
        signals = {k: signal("supported") for k in scoring.WEIGHTS}
        result = scoring.score_account({"account": "A", "signals": signals})
        self.assertEqual((result["score_min"], result["score_max"], result["priority"]), (100, 100, "High"))

    def test_contradicted_industry(self):
        result = scoring.score_account({"account": "B", "signals": {"industry_fit": signal("contradicted")}})
        self.assertEqual(result["priority"], "Out of ICP")
        self.assertEqual(result["score_max"], 70)

    def test_evidence_required(self):
        with self.assertRaises(ValueError):
            scoring.score_account({"account": "A", "signals": {"industry_fit": {"status": "supported"}}})

    def test_csv_formula_escape(self):
        rows = scoring.rank_accounts([{"account": "=1+1", "signals": {}}])
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "out.csv"
            scoring.write_csv(rows, path)
            with path.open(encoding="utf-8-sig", newline="") as f:
                self.assertEqual(next(csv.DictReader(f))["account"], "'=1+1")

    def test_invalid_state(self):
        with self.assertRaises(ValueError):
            scoring.score_account({"account": "A", "signals": {"industry_fit": {"status": "maybe"}}})


if __name__ == "__main__":
    unittest.main()
