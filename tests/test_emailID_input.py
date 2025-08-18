import pytest
from playwright.sync_api import sync_playwright

URL = "https://qa-practice.netlify.app/bugs-form"

# Test data

INVALID_PHONE = "1234@abcd!"
VALID_PHONE = "0212345678"
FIRST_NAME = "Amruta"
LAST_NAME = "Desh"
VALID_EMAIL_ID = "am@test.com"
INVALID_EMAIL_ID = "amamamama"
PASSWORD = "amPass123"

@pytest.fixture(scope="session")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)  # headless=False if you want to see browser
        context = browser.new_context()
        yield context
        browser.close()

# *** This is just a test file. Need to add test functions yet ***
