# Software QA Portfolio

[![Playwright UI Tests](https://github.com/Anara978/qa-portfolio/actions/workflows/playwright.yml/badge.svg)](https://github.com/Anara978/qa-portfolio/actions/workflows/playwright.yml)

**Anara Ashmukhanbetova**  
**Manual Testing | REST API Testing | Postman Test Automation | SQL | Python | Playwright | Pytest | GitHub Actions**

Hands-on QA projects covering manual testing, REST API testing, and UI test automation with Python, Playwright, and Pytest. Projects include documented test cases, defect investigations, automated test execution through GitHub Actions, and HTML test reporting.

## Featured Work

### 1. Recruitment API — End-to-End Automated Checks (Postman)
- [Postman collection](api-testing/recruit-e2e-v2.postman_collection.json) — 14 linked API requests, dynamic IDs, authentication and cleanup.
- **116 automated Postman checks passed; 0 failed** in the recorded Collection Runner execution (November 19, 2026).
- [Sanitized test execution results](api-testing/recruit-e2e-v2-test-run-results.json), including request-level evidence.
- Tools: Postman, JavaScript `pm.test()` / `pm.expect()`, REST, JSON and environment variables.

### 2. Scientific Calculator — Manual UI Testing
- [Manual test cases and observed results](manual-testing/calculator/test-cases.md) — two responsive viewport scenarios, both linked to recorded evidence.
- [Bug report with screenshots](manual-testing/calculator/bug-report-01.md) — nonresponsive buttons investigated with Chrome DevTools and Safari Web Inspector.
- **Scope:** Button failures were observed in Chrome; Safari was used for element inspection, not confirmed defect reproduction. Chrome version was not recorded; no fix retest claimed.

### 3. Swagger Petstore — API Testing
- [Postman collection](api-testing/swagger-petstore.postman_collection.json) and [environment example](api-testing/petstore.postman_environment.json).
- Create/update/delete and image-upload exercises, including HTTP 404 and 415 investigations.
- [API project documentation and run instructions](api-testing/README.md).

### 4. SauceDemo — Python & Playwright UI Automation
- [Project source, coverage and run instructions](playwright-python-saucedemo/README.md).
- Positive and negative login, shopping cart verification, five locator strategies and two introductory exercises.
- **5 pytest executions passed; 0 failed** on Chromium (November 25, 2026, original coursework run).

### 5. The Internet & DemoQA — Python & Playwright UI Automation
- [Project source and run instructions](playwright-python-ui/README.md).
- Eight functional UI scenarios; original coursework passed locally on December 2, 2026 (author-reported). Curated revision pending rerun.

## Skills & Tools

- **Manual QA:** functional and responsive UI testing, writing and executing test cases, documenting defects, Jira coursework.
- **API QA & automation:** Postman, REST requests, HTTP status codes, JSON validation, JavaScript-based automated Postman checks, Collection Runner.
- **Investigation & data:** Chrome DevTools, Safari Web Inspector, HTML/CSS fundamentals, SQL, Git/GitHub.
- **Currently learning:** Python, pytest, Playwright with Python, AI-assisted testing.

## Test Automation — Ongoing Development

**Already implemented:** Automated REST API checks in Postman, with a documented execution of 116 passing assertions.

**UI automation:** [Python, pytest and Playwright coursework](playwright-python-saucedemo/README.md), with recorded passing local executions. CI/CD remains in progress.

> Evidence is limited to observed test executions and documented artifacts; unverified browser coverage or post-fix retests are not claimed.
