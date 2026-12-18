"""Reusable browser actions shared by all page objects."""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import settings

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, settings.EXPLICIT_WAIT)

    def open(self, url):
        self.driver.get(url)

    def get_title(self):
        return self.driver.title

    def wait_for_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def is_visible(self, locator):
        try:
            return self.wait_for_visible(locator).is_displayed()
        except Exception:
            return False

    def click(self, locator):
        self.wait_for_clickable(locator).click()

    def type_text(self, locator, value):
        element = self.wait_for_visible(locator)
        element.clear()
        element.send_keys(value)
