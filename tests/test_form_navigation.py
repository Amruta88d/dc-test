import pytest
from playwright.sync_api import sync_playwright, TimeoutError

URL = "https://qa-practice.netlify.app/bugs-form"

# Test data
FIRST_NAME = "Amruta"
LAST_NAME = "Desh"
PHONE = "0275555555"
PASSWORD = "amPass123"

@pytest.fixture(scope="session")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        yield context
        browser.close()

def fill_and_submit_form(page):
    page.goto(URL)
    page.fill("#firstName", FIRST_NAME)
    page.fill("#lastName", LAST_NAME)
    page.fill("#phone", PHONE)
    page.fill("#password", PASSWORD)
    page.click("button[type='submit']")

# Pass test: Submit button triggers form submission confirmation
def test_submit_button_triggers_submission(browser_context):
    page = browser_context.new_page()
    fill_and_submit_form(page)
    page.wait_for_selector("text=Successfully registered the following information", timeout=5000)
    assert page.is_visible("text=Successfully registered the following information")

# Fail test: Simulating clicking a non-existent navigation button
def test_navigation_to_home_button_does_not_exist(browser_context):
    page = browser_context.new_page()
    page.goto(URL)

    # This will raise TimeoutError and fail the test
    # with pytest.raises(TimeoutError):
    page.click("#goHome", timeout=3000)