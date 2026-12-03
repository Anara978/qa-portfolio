from playwright.sync_api import Page, expect


def test_add_remove_elements(page: Page) -> None:
    page.goto("https://the-internet.herokuapp.com/add_remove_elements/")
    page.get_by_role("button", name="Add Element").click()
    expect(page.get_by_role("button", name="Delete")).to_be_visible()
    page.get_by_role("button", name="Add Element").click()
    expect(page.get_by_role("button", name="Delete").nth(1)).to_be_visible()
    page.get_by_role("button", name="Add Element").click()
    expect(page.get_by_role("button", name="Delete").nth(2)).to_be_visible()
    page.get_by_role("button", name="Delete").nth(2).click()
    page.get_by_role("button", name="Delete").nth(1).click()
    page.get_by_role("button", name="Delete").click()
    expect(page.get_by_role("button", name="Add Element")).to_be_visible()
    expect(page.get_by_role("button", name="Delete")).to_have_count(0)
