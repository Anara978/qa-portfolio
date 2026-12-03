from playwright.sync_api import Page, expect


def test_drag_and_drop(page: Page) -> None:
    page.goto("https://the-internet.herokuapp.com/")
    page.get_by_role("link", name="Drag and Drop").click()
    column_a = page.locator("#column-a")
    column_b = page.locator("#column-b") 
    column_a.drag_to(column_b)
    expect(column_a).to_have_text("B")
    expect(column_b).to_have_text("A")
