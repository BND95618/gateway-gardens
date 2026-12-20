import os
from pathlib import Path
from dotenv import load_dotenv
import pytest
from playwright.sync_api import Browser, expect

AUTH_FILE = Path(".auth/user.json")

@pytest.fixture(scope="session")
def auth_state(browser: Browser, base_url: str):
    print("\n")
    print("============================================================")
    print(f"Tests running on: {browser.browser_type.name}")
    print("============================================================")
    print("STEP: Authenticate the Test User")
    load_dotenv()
    username = os.getenv("TEST_USERNAME")
    password = os.getenv("TEST_PASSWORD")

    if not username or not password:
        raise ValueError("TEST_USERNAME and TEST_PASSWORD must be set in your environment or .env file.")

    # Ensure the .auth directory exists
    AUTH_FILE.parent.mkdir(parents=True, exist_ok=True)

    # Create an isolated context and page to perform the login
    context = browser.new_context(base_url=base_url)
    page = context.new_page()

    # Navigate using the configured --base-url
    page.goto("/")

    # Perform authentication steps
    page.get_by_role("button", name="Account").click()
    page.get_by_role("button", name="Login").click()

    login_modal = page.locator("#login_modal")
    expect(login_modal).to_be_visible()

    page.get_by_label("Username").fill(username)
    page.get_by_label("Password").fill(password)
    page.locator("#id_login_button").click()

    # Confirm login succeeded and modal closed
    expect(login_modal).to_be_hidden()
    # AR: verify an authenticated UI element is visible before saving state
    # expect(page.get_by_role("button", name="Logout")).to_be_visible()

    # Save cookies and local storage to a JSON file
    context.storage_state(path=AUTH_FILE)
    context.close()

    print("==================================================================")

    return str(AUTH_FILE)

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args, auth_state):
    return {
        **browser_context_args,
        "storage_state": auth_state,
    }