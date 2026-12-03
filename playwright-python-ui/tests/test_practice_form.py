from playwright.sync_api import Page, expect
from pathlib import Path

def test_practice_form(page: Page) -> None:
    page.goto("https://demoqa.com/automation-practice-form")
    page.get_by_role("textbox", name="First Name").click()
    page.get_by_role("textbox", name="First Name").fill("Josh")
    page.get_by_role("textbox", name="Last Name").click()
    page.get_by_role("textbox", name="Last Name").fill("Smith")
    page.get_by_role("textbox", name="name@example.com").click()
    page.get_by_role("textbox", name="name@example.com").fill("josh@example.com")
    page.get_by_role("radio", name="Male", exact=True).check()
    page.get_by_role("textbox", name="Mobile Number").click()
    page.get_by_role("textbox", name="Mobile Number").fill("1234567891")
    page.locator("#dateOfBirthInput").click()
    page.get_by_role("gridcell", name="Choose Monday, November 30th,").click()
    page.locator("#dateOfBirthInput").fill("30 Nov 2026")
    page.locator("#subjectsContainer div").nth(3).click()
    page.locator("#subjectsInput").fill("maths")
    page.get_by_role("option", name="Maths").click()
    page.get_by_text("Sports",exact=True).click()
    assert page.get_by_role("checkbox", name="Sports").is_checked()
    page.get_by_role("textbox", name="Current Address").click()
    page.get_by_role("textbox", name="Current Address").fill("123 main street")
    picture = Path(__file__).resolve().parent.parent / "test_data" / "photo.png"
    assert picture.is_file(), f"file not found: {picture}"
    page.locator("#uploadPicture").set_input_files(picture)
    page.locator("#state svg").click()
    page.get_by_role("option", name="NCR").click()
    page.locator("#city > .css-13cymwt-control > .css-1wy0on6 > .css-1xc3v61-indicatorContainer").click()
    page.get_by_role("option", name="Delhi").click()
    page.get_by_role("button", name="Submit").click()
    expect(page.get_by_role("dialog", name="Thanks for submitting the form")).to_be_visible()
    expect(page.get_by_text("Josh Smith", exact=True)).to_be_visible()
