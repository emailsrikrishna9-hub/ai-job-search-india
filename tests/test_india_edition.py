"""Checks for the India MBA edition's own additions."""
import subprocess
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

class IndiaEdition(unittest.TestCase):
    def test_pdf_tool_refuses_a_file_that_is_not_html(self):
        result = subprocess.run(
            [sys.executable, str(REPO / "tools" / "html_to_pdf.py"), str(REPO / "README.md")],
            capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)

    def test_store_accepts_the_connector_source_named_in_the_skill(self):
        source = (REPO / "tools" / "scrape_state.py").read_text(encoding="utf-8")
        skill = (REPO / ".claude/skills/job-scraper/SKILL.md").read_text(encoding="utf-8")
        self.assertIn('"connector"', source)
        self.assertIn('"source": "connector"', skill)

    def test_active_templates_exist(self):
        for path in ("templates/cv/india-one-page", "templates/cover_letters/india-note"):
            self.assertTrue((REPO / path / "template.html").is_file())
            self.assertTrue((REPO / path / "TEMPLATE.md").is_file())


if __name__ == "__main__":
    unittest.main()
