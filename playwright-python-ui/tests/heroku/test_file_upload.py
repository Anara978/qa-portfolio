from playwright.sync_api import Page, expect
from pathlib import Path 

def test_file_upload(page: Page) -> None:
    page.goto("https://the-internet.herokuapp.com/upload")
    file = Path(__file__).resolve().parents[2] / "test_data" / "example.txt"
    assert file.is_file(), f"file not found:{file}"
    page.locator("#file-upload").set_input_files(file)
    page.get_by_role("button", name="Upload").click()
    expect(page.get_by_text("example.txt")).to_be_visible()
