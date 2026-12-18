"""TC-4 and TC-5: authenticated home page validations."""
from config import settings
from pages.login_page import LoginPage
from pages.home_page import HomePage
from utils.excel_reader import ExcelReader


from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def _login(driver):
    credentials = ExcelReader.read_login_credentials()

    login_page = LoginPage(driver)
    login_page.open_login_page(settings.BASE_URL)

    login_page.login(
        credentials["user_id"],
        credentials["password"]
    )

    # Wait until successful login navigation is completed
    WebDriverWait(driver, 15).until(
        EC.title_is(settings.HOME_PAGE_TITLE)
    )

    return HomePage(driver)


# def _login(driver):
#     credentials = ExcelReader.read_login_credentials()
#     login_page = LoginPage(driver)
#     login_page.open_login_page(settings.BASE_URL)
#     login_page.login(credentials["user_id"], credentials["password"])
#     return HomePage(driver)

def test_tc04_validate_manager_home_page_title(driver):
    home_page = _login(driver)
    assert home_page.get_title() == settings.HOME_PAGE_TITLE

def test_tc05_validate_manager_and_new_customer_links(driver):
    home_page = _login(driver)
    assert home_page.are_required_links_displayed(), (
        "Expected both 'Manager' and 'New Customer' hyperlinks on the home page."
    )
