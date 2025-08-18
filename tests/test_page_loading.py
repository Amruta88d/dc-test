import pytest
from playwright.sync_api import sync_playwright

URL = "https://qa-practice.netlify.app/bugs-form"

# Test data

INVALID_PHONE = "1234@abcd!"
VALID_PHONE = "0212345678"
FIRST_NAME = "Amruta"
LAST_NAME = "Desh"
PASSWORD = "amPass123"

@pytest.fixture(scope="session")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)  # headless=False if you want to see browser
        context = browser.new_context()
        yield context
        browser.close()

def test_phone_valid_input(browser_context):
    page = browser_context.new_page()
    page.goto(URL)

    # Wait for input fields
    page.wait_for_selector("#phone")

    # Test : Pass
    page.fill("#firstName", FIRST_NAME)
    page.fill("#lastName", LAST_NAME)
    page.fill("#phone", VALID_PHONE)  
    page.fill("#password", PASSWORD)
    page.click("button[type='submit']")

    entered_value = page.input_value("#phone")

    print(f"Phone entered: {entered_value}")
    assert entered_value == VALID_PHONE, "Valid phone number should be accepted"

def test_phone_invalid_input(browser_context):
    page = browser_context.new_page()
    page.goto(URL)

    # Wait for input fields
    page.wait_for_selector("#phone")

    # Test : Fail
    page.fill("#firstName", FIRST_NAME)
    page.fill("#lastName", LAST_NAME)
    page.fill("#phone", INVALID_PHONE)  
    page.fill("#password", PASSWORD)
    page.click("button[type='submit']")

    # entered_value = page.input_value("input[name='phone']")
    # print(f"Phone entered: {entered_value}")
    # assert entered_value == INVALID_PHONE, "Browser accepts invalid phone number"

    try:
        error_msg = page.text_content(".error")  # Adjust ".error" if your form shows error differently
    except:
        error_msg = None

    print(f"Error message: {error_msg}")
    assert error_msg is not None, "Invalid phone number should trigger an error"