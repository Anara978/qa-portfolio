# UI Test Automation — Python, Playwright & pytest

Eight functional scenarios on The Internet (Heroku) and DemoQA: add/remove elements, checkboxes, drag and drop, dropdown, file upload, login, hovers and form submission.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium
python -m pytest -v
```

Run from this project directory. Windows PowerShell activation: `.venv\Scripts\Activate.ps1`.

## Evidence and limitations

Original coursework passed locally on December 2, 2026 (author-reported). This curated version excludes duplicates and introductory Codegen variants, renames functions, adds a removal assertion and uses a synthetic PNG fixture. This exact revision has not been rerun. The DemoQA date selection depends on the displayed calendar month; external demo sites may change. No CI or cross-browser results claimed.
