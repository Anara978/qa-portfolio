from playwright.sync_api import Page, expect


def test_checkbox(page: Page) -> None:
    checkbox1 = page.get_by_role("checkbox").first
    checkbox2 = page.get_by_role("checkbox").last
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkbox1.check()
    checkbox2.uncheck()
    expect(checkbox1).to_be_checked()
    expect(checkbox2).to_be_checked(checked=False)
