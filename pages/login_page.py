"""Page object for the Guru99 Bank login page."""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    USER_ID = (By.NAME, "uid")
    PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON = (By.NAME, "btnLogin")
    RESET_BUTTON = (By.NAME, "btnReset")

    def open_login_page(self, url):
        self.open(url)

    def is_login_form_displayed(self):
        return all(self.is_visible(locator) for locator in (
            self.USER_ID, self.PASSWORD, self.LOGIN_BUTTON, self.RESET_BUTTON
        ))

    def login(self, user_id, password):
        self.type_text(self.USER_ID, user_id)
        self.type_text(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)
