import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import humanspot

class HumanSpotTests(unittest.TestCase):
    def test_only_disagreements_are_queued(self):
        items = humanspot.queue([
            {"id": "1", "judge_a": "pass", "judge_b": "fail"},
            {"id": "2", "judge_a": "pass", "judge_b": "pass"},
        ])
        self.assertEqual([item["id"] for item in items], ["1"])

    def test_agreement_queue_is_empty(self):
        self.assertEqual(humanspot.queue([{"id": "2", "judge_a": "fail", "judge_b": "fail"}]), [])

    def test_empty_input(self):
        self.assertEqual(humanspot.queue([]), [])

    def test_missing_field_rejected(self):
        with self.assertRaises(ValueError):
            humanspot.queue([{"id": "1"}])

if __name__ == "__main__":
    unittest.main()
