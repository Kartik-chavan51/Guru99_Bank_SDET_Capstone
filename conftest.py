"""Pytest fixtures and failure screenshots."""
from datetime import datetime
from pathlib import Path
import pytest
from config import settings
from utils.driver_factory import DriverFactory

@pytest.fixture
def driver():
    browser = DriverFactory.create_driver()
    yield browser
    browser.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed and settings.SCREENSHOT_ON_FAILURE:
        browser = item.funcargs.get("driver")
        if browser:
            screenshot_dir = Path(__file__).resolve().parent / "screenshots"
            screenshot_dir.mkdir(exist_ok=True)
            safe_name = "".join(c if c.isalnum() or c in "-_" else "_" for c in item.name)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            browser.save_screenshot(str(screenshot_dir / f"{safe_name}_{timestamp}.png"))
