import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from helpers.helpers import generate_unique_user
from pages.auth_page import AuthPage


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="Browser: chrome or firefox")


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    browser = request.param

    if browser == "chrome":
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service)
    elif browser == "firefox":
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service)
    else:
        raise ValueError(f"Unsupported browser: {browser}")

    driver.get("https://stellarburgers.education-services.ru/")
    driver.maximize_window()

    yield driver

    driver.quit()

@pytest.fixture
def auth_user(driver):
    """Фикстура создаёт авторизованного пользователя и удаляет его после теста"""
    user_data = generate_unique_user()
    
    auth_page = AuthPage(driver)
    auth_page.register_and_login(user_data)
    
    yield user_data
    
    auth_page.logout()