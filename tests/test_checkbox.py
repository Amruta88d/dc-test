import pytest
from playwright.sync_api import sync_playwright, expect

URL = "https://qa-practice.netlify.app/bugs-form"

def test_checkbox_click_behavior():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(URL)

        # Locate the checkbox
        checkbox = page.locator('input[type="checkbox"]')

        # Ensure it's visible
        expect(checkbox).to_be_visible()

        # # Check initial state
        # assert checkbox.is_checked() is False, "Checkbox should be initially unchecked"

        # # Try clicking the checkbox
        # checkbox.click()

        # # Assert it is checked — this should fail if click doesn't toggle it
        # assert checkbox.is_checked(), "Checkbox click did not toggle it to checked"

        try:
            assert checkbox.is_checked(), "Checkbox should not be checked initially"
            checkbox.click()
            assert checkbox.is_checked(), "Checkbox did not get checked after click"
        except AssertionError as e:
            print("DEBUG: Checkbox state after click:", checkbox.is_checked())
            raise e  # re-raise to ensure test still fails

        browser.close()