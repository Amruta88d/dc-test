import pytest
from playwright.sync_api import sync_playwright

# Test data
FIRST_NAME = "Amruta"
LAST_NAME = "Desh"
PHONE = "0275555555"
PASSWORD = "amPass123"  # 12 characters
SHORT_PASSWORD = "4567"         # Too short
LONG_PASSWORD = "a" * 21         # Too long

URL = "https://qa-practice.netlify.app/bugs-form"

@pytest.fixture(scope="session")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        yield context
        browser.close()

def fill_form(page, first_name, last_name, phone, password):
    page.goto(URL)
    page.fill("#firstName", first_name)
    page.fill("#lastName", last_name)
    page.fill("#phone", phone)
    page.fill("#password", password)
    page.click("button[type='submit']")

# Test pass: Successful form submission
def test_successful_form_submission(browser_context):
    page = browser_context.new_page()
    fill_form(page, FIRST_NAME, LAST_NAME, PHONE, PASSWORD)
   # print(page.content())
   # assert "Thanks for submitting the form" in page.content()
    assert "Successfully registered the following information" in page.content()

# Test fail: Due to invalid short password
def test_password_too_short(browser_context):
    page = browser_context.new_page()
    fill_form(page, FIRST_NAME, LAST_NAME, PHONE, SHORT_PASSWORD)
    
    try:
        assert "Password must be at least 6 characters" in page.content() or "error" in page.content().lower()
    except AssertionError:
        print("Test failed: Password was too short but no error message shown.")
        raise

# Test fail: Due to invalid too long password
def test_password_too_long(browser_context):
    page = browser_context.new_page()
    fill_form(page, FIRST_NAME, LAST_NAME, PHONE, LONG_PASSWORD)
    
    try:
        assert "Password must be no more than 20 characters" in page.content() or "error" in page.content().lower()
    except AssertionError:
        print("❌ Test failed: Password was too long but no error message shown.")
        raise