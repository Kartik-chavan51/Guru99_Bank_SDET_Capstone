"""Creates supported browser drivers using Selenium Manager."""
from selenium import webdriver
from config import settings

class DriverFactory:
    @staticmethod
    def create_driver():
        if settings.BROWSER == "chrome":
            options = webdriver.ChromeOptions()
            options.add_argument("--start-maximized")
            options.add_argument("--disable-notifications")
            options.add_argument("--disable-popup-blocking")
            if settings.HEADLESS:
                options.add_argument("--headless=new")
                options.add_argument("--window-size=1920,1080")
            driver = webdriver.Chrome(options=options)
        elif settings.BROWSER == "edge":
            options = webdriver.EdgeOptions()
            options.add_argument("--start-maximized")
            options.add_argument("--disable-notifications")
            if settings.HEADLESS:
                options.add_argument("--headless=new")
                options.add_argument("--window-size=1920,1080")
            driver = webdriver.Edge(options=options)
        else:
            raise ValueError(f"Unsupported browser: {settings.BROWSER}")

        driver.implicitly_wait(settings.IMPLICIT_WAIT)
        return driver
