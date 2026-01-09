import pytest
from playwright.sync_api import sync_playwright, Page, Browser
import os

BASE_URL = os.getenv("BASE_URL", "https://keryar.com")
HEADLESS_MODE = os.getenv("HEADLESS", "false").lower() == "true"


@pytest.fixture(scope="session")
def browser():
    """Create browser instance"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=HEADLESS_MODE)
        yield browser
        browser.close()


@pytest.fixture(scope="function")
def page(browser: Browser) -> Page:
    """Create page for each test"""
    context = browser.new_context(viewport={"width": 1920, "height": 1080})
    page = context.new_page()
    yield page
    context.close()


@pytest.fixture(scope="function")
def mobile_page(browser: Browser) -> Page:
    """Create mobile page"""
    context = browser.new_context(
        viewport={"width": 375, "height": 667},
        user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X)"
    )
    page = context.new_page()
    yield page
    context.close()


@pytest.fixture(scope="function")
def tablet_page(browser: Browser) -> Page:
    """Create tablet page"""
    context = browser.new_context(
        viewport={"width": 768, "height": 1024},
        user_agent="Mozilla/5.0 (iPad; CPU OS 14_0 like Mac OS X)"
    )
    page = context.new_page()
    yield page
    context.close()


def pytest_configure(config):
    """Configure pytest markers"""
    config.addinivalue_line("markers", "smoke: Smoke tests")
    config.addinivalue_line("markers", "navigation: Navigation tests")
    config.addinivalue_line("markers", "forms: Form tests")
    config.addinivalue_line("markers", "responsive: Responsive design tests")
    config.addinivalue_line("markers", "performance: Performance tests")
    config.addinivalue_line("markers", "accessibility: Accessibility tests")