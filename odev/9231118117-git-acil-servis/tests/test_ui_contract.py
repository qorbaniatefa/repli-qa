import unittest
from pathlib import Path


class UiContractTests(unittest.TestCase):
    def test_page_has_question_waiting_and_result_regions(self):
        page = (Path(__file__).resolve().parents[1] / "index.html").read_text(encoding="utf-8")
        for required_id in ("query", "ask-button", "waiting", "result", "clip-title", "reason", "latency"):
            self.assertIn(f'id="{required_id}"', page)
        self.assertIn("GIT_REFLOG_01", page)
        self.assertIn("GIT_SAFE_01", page)
