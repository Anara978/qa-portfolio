from playwright.sync_api import Page, expect

def test_dropdown(page: Page) -> None:
    dropdown = page.locator("#dropdown")

    page.goto("https://the-internet.herokuapp.com/dropdown")

    expect(dropdown).to_be_visible()
    dropdown.select_option("1")
    expect(dropdown).to_have_value("1")
    dropdown.select_option("2")
    expect(dropdown).to_have_value("2")
