"""Page object for the Guru99 Bank manager home page."""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class HomePage(BasePage):
    MANAGER_LINK = (By.LINK_TEXT, "Manager")
    NEW_CUSTOMER_LINK = (By.LINK_TEXT, "New Customer")

    def are_required_links_displayed(self):
        return (
            self.is_visible(self.MANAGER_LINK)
            and self.is_visible(self.NEW_CUSTOMER_LINK)
        )
