from playwright.sync_api import Page, expect


def test_hovers(page: Page) -> None: 
    page.goto("https://the-internet.herokuapp.com/hovers")
    image1 = page.get_by_role("img", name="User Avatar").first
    image2 = page.get_by_role("img", name="User Avatar").nth(1)
    image3 = page.get_by_role("img", name="User Avatar").nth(2)   
    image1.hover()
    expect(page.get_by_text("name: user1")).to_be_visible()
    image2.hover()
    expect(page.get_by_text("name: user2")).to_be_visible()

    image3.hover()
    expect(page.get_by_text("name: user3")).to_be_visible()
