import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCORE = Path(__file__).with_name("score.py")


def score(expected, predictions):
    meetings = {}
    for meeting, task in expected:
        meetings.setdefault(meeting, []).append({"task": task, "owner": None, "due": None, "kind": "neither"})
    truth = {"meetings": [{"meeting": k, "items": v} for k, v in meetings.items()]}
    with tempfile.TemporaryDirectory() as d:
        r, t = Path(d) / "result.json", Path(d) / "truth.json"
        r.write_text(json.dumps({"tasks": predictions}), encoding="utf-8")
        t.write_text(json.dumps(truth), encoding="utf-8")
        return subprocess.check_output([sys.executable, str(SCORE), str(r), str(t)], encoding="utf-8")


def row(meeting, task):
    return {"meeting": meeting, "task": task, "owner": None, "due": None}


class MatchTests(unittest.TestCase):
    def test_blank_is_not_match(self):
        self.assertIn("찾은 것 0개", score([(1, "문서 검토")], [row(1, "")]))

    def test_null_is_not_match(self):
        self.assertIn("찾은 것 0개", score([(1, "문서 검토")], [row(1, None)]))

    def test_no_cross_meeting(self):
        self.assertIn("찾은 것 0개", score([(1, "문서 검토")], [row(2, "문서 검토")]))

    def test_ambiguous_partial_not_counted(self):
        self.assertIn("찾은 것 0개", score([(1, "문서 검토"), (1, "문서 작성")], [row(1, "문서")]))

    def test_exact_before_partial(self):
        self.assertIn("찾은 것 1개", score([(1, "문서 검토"), (1, "문서")], [row(1, "문서")]))

    def test_duplicate_prediction_penalizes_precision(self):
        out = score([(1, "문서 검토")], [row(1, "문서 검토"), row(1, "문서 검토")])
        self.assertIn("Precision=0.5000 Recall=1.0000 F1=0.6667", out)

    def test_unique_partial(self):
        self.assertIn("찾은 것 1개", score([(1, "문서 검토")], [row(1, "문서 검토 진행")]))


if __name__ == "__main__":
    unittest.main()
