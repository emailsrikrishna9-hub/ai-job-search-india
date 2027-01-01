#!/usr/bin/env python3
"""Print an HTML resume or cover note to PDF with an installed Chromium browser.

Needs no LaTeX. JavaScript and network access are not needed by the templates.
Usage: python3 tools/html_to_pdf.py cv/main_acme_intern.html
"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]
ON_PATH = ["google-chrome", "chromium", "chromium-browser", "microsoft-edge"]


def find_browser():
    override = os.environ.get("JOB_SEARCH_BROWSER")
    if override:
        return override
    for path in CANDIDATES:
        if Path(path).exists():
            return path
    for name in ON_PATH:
        found = shutil.which(name)
        if found:
            return found
    return None


def main(argv):
    if len(argv) != 2:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    source = Path(argv[1]).resolve()
    if source.suffix != ".html" or not source.is_file():
        print(f"not an HTML file: {source}", file=sys.stderr)
        return 2
    browser = find_browser()
    if not browser:
        print("no Chrome, Edge or Chromium found; set JOB_SEARCH_BROWSER", file=sys.stderr)
        return 1
    target = source.with_suffix(".pdf")
    # A failed print must never leave an old PDF to be mistaken for the new one.
    if target.exists():
        target.unlink()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) if sys.version_info >= (3, 10) else tempfile.TemporaryDirectory() as profile:
        try:
            result = subprocess.run(
                [browser, "--headless=new", "--disable-gpu", "--no-first-run",
                 f"--user-data-dir={profile}", "--no-pdf-header-footer",
                 f"--print-to-pdf={target}", source.as_uri()],
                capture_output=True, text=True, timeout=45)
        except subprocess.TimeoutExpired:
            if not target.exists():
                print("browser timed out without writing a PDF", file=sys.stderr)
                return 1
            result = None
    if not target.exists() or target.stat().st_size == 0:
        print(result.stderr if result else "no PDF written", file=sys.stderr)
        return 1
    print(f"Output written on {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
