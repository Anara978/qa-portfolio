from playwright.sync_api import Page, expect

def test_valid_login(page: Page) -> None:
    username = page.get_by_role("textbox", name="Username")
    password = page.get_by_role("textbox", name="Password")
    login_button = page.get_by_role("button", name="Login")

    page.goto("https://the-internet.herokuapp.com/login")
    username.fill("tomsmith")
    password.fill("SuperSecretPassword!")
    login_button.click()
    expect(
        page.get_by_role("heading", name="Welcome to the Secure Area.")
    ).to_be_visible()
