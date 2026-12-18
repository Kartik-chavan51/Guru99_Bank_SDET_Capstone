"""TC-1, TC-2 and TC-3: login page checks and successful login."""
from config import settings
from pages.login_page import LoginPage
from pages.home_page import HomePage
from utils.excel_reader import ExcelReader

def test_tc01_validate_login_page_title(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page(settings.BASE_URL)
    assert login_page.get_title() == settings.LOGIN_PAGE_TITLE

def test_tc02_validate_login_page_ui_elements(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page(settings.BASE_URL)
    assert login_page.is_login_form_displayed(), (
        "Expected UserID, Password, LOGIN and RESET elements to be visible."
    )

def test_tc03_successful_login_using_excel_credentials(driver):
    credentials = ExcelReader.read_login_credentials()
    login_page = LoginPage(driver)
    login_page.open_login_page(settings.BASE_URL)
    login_page.login(credentials["user_id"], credentials["password"])
    home_page = HomePage(driver)
    assert home_page.is_visible(home_page.MANAGER_LINK), (
        "Login did not reach the manager home page. Check that the Excel credentials are valid."
    )
