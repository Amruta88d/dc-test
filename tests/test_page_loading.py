import pytest
from playwright.sync_api import sync_playwright, TimeoutError

URL = "https://qa-practice.netlify.app/bugs-form"
INVALID_URL = "https://qa-practice.netlify.app/bug-form1234"

@pytest.fixture(scope="session")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)  # headless=False shows UI
        context = browser.new_context()
        yield context
        browser.close()

# Passed test: Page loads and form header is present
def test_form_page_loads_successfully(browser_context):
    page = browser_context.new_page()
    page.goto(URL)
    # Use a known element from the form to verify page loaded
    assert page.is_visible("text = CHALLENGE - Spot the BUGS!")

# Failed test: Invalid URL 
def test_form_page_fails_to_load(browser_context):
    page = browser_context.new_page()
    page.goto(INVALID_URL)
    
    assert page.is_visible("text=Bug submission form")   # This will fail because form header should NOT be present