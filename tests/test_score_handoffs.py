import unittest

from scripts.score_handoffs import score


class ScoreHandoffsTests(unittest.TestCase):
    def setUp(self):
        self.fixtures = [{"id": "item", "expected": "value"}]
        self.row = {"case": "item", "variant": "baseline",
                    "recipient": {"answer": "value ", "exact_match": False}}

    def test_whitespace_counts_and_recorded_outcome_is_verified(self):
        result = score(self.fixtures, {"runs": [self.row]})
        self.assertEqual(result["baseline"]["mismatches"], ["item"])
        self.row["recipient"]["exact_match"] = True
        with self.assertRaisesRegex(ValueError, "disagrees"):
            score(self.fixtures, {"runs": [self.row]})

    def test_declared_conditions_must_all_be_present_under_their_recorded_names(self):
        variants = ["baseline", "current"]
        for rows in ([self.row], [self.row, dict(self.row, variant="other")]):
            with self.subTest(rows=rows), self.assertRaisesRegex(ValueError, "Expected variants"):
                score(self.fixtures, {"runs": rows}, variants)
        rows = [self.row, dict(self.row, variant="current")]
        self.assertEqual(set(score(self.fixtures, {"runs": rows}, variants)), set(variants))

    def test_repeated_and_missing_cases_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "repeated"):
            score(self.fixtures, {"runs": [self.row, self.row]})
        self.fixtures.append({"id": "other", "expected": "other"})
        with self.assertRaisesRegex(ValueError, "Incomplete"):
            score(self.fixtures, {"runs": [self.row]})
