import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
import uuid

def generate_unique_user():
    """Генерирует уникальные данные для регистрации"""
    email = f"user_{uuid.uuid4()}@test.com"
    return {
        "email": email,
        "password": "password123",
        "name": "TestUser"
    }


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="Browser: chrome or firefox")

@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    """Фикстура для запуска браузеров Chrome и Firefox"""
    browser = request.param
    
    # Если в командной строке указан конкретный браузер, используем только его
    cmd_browser = request.config.getoption("--browser")
    if cmd_browser != "chrome" and cmd_browser != "firefox":
        # Если указан конкретный браузер, запускаем только его
        if cmd_browser == "chrome":
            browsers = ["chrome"]
        elif cmd_browser == "firefox":
            browsers = ["firefox"]
        else:
            browsers = [browser]
    else:
        browsers = [browser]

    if browser not in browsers:
        pytest.skip(f"Браузер {browser} не выбран для запуска")
    
    if browser == "chrome":
        try:
            service = ChromeService(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service)
        except Exception as e:
            print(f"Ошибка запуска Chrome: {e}")
            pytest.skip(f"Не удалось запустить Chrome: {e}")
    elif browser == "firefox":
        try:
            service = FirefoxService(GeckoDriverManager().install())
            driver = webdriver.Firefox(service=service)
        except Exception as e:
            print(f"Ошибка запуска Firefox: {e}")
            pytest.skip(f"Не удалось запустить Firefox: {e}")
    else:
        raise ValueError(f"Unsupported browser: {browser}")
    driver.get("https://stellarburgers.education-services.ru/")
    driver.maximize_window()

    yield driver

    driver.quit()

@pytest.fixture
def auth_user(driver):
    """
    Регистрирует пользователя через UI, затем выполняет вход.
    После теста выходит из аккаунта.
    """
    user_data = generate_unique_user()
    
    # ========== ШАГ 1: РЕГИСТРАЦИЯ ==========
    driver.get("https://stellarburgers.education-services.ru/register")
    
    # Поле "Имя"
    name_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//label[text()='Имя']/following-sibling::input"))
    )
    name_input.send_keys(user_data["name"])

    # Поле "Email"
    email_input = driver.find_element(By.XPATH, "//label[text()='Email']/following-sibling::input")
    email_input.send_keys(user_data["email"])
    
    # Поле "Пароль"
    password_input = driver.find_element(By.XPATH, "//label[text()='Пароль']/following-sibling::input")
    password_input.send_keys(user_data["password"])
    
    # Кнопка "Зарегистрироваться"
    register_btn = driver.find_element(By.XPATH, "//button[text()='Зарегистрироваться']")
    register_btn.click()
    
    # ========== ШАГ 2: ОЖИДАНИЕ ПЕРЕХОДА НА СТРАНИЦУ ЛОГИНА ==========
    WebDriverWait(driver, 10).until(
        EC.url_to_be("https://stellarburgers.education-services.ru/login")
    )

    # ========== ШАГ 3: ВХОД ПО EMAIL И ПАРОЛЮ ==========
    # Поле "Email" на странице логина
    email_input_login = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//label[text()='Email']/following-sibling::input"))
    )
    email_input_login.send_keys(user_data["email"])
    
    # Поле "Пароль" на странице логина
    password_input_login = driver.find_element(By.XPATH, "//label[text()='Пароль']/following-sibling::input")
    password_input_login.send_keys(user_data["password"])
    
    # Кнопка "Войти"
    login_btn = driver.find_element(By.XPATH, "//button[text()='Войти']")
    login_btn.click()

    # ========== ШАГ 4: ОЖИДАНИЕ ПЕРЕХОДА НА ГЛАВНУЮ ==========
    WebDriverWait(driver, 10).until(
        EC.url_to_be("https://stellarburgers.education-services.ru/")
    )
    
    # Возвращаем данные пользователя
    yield user_data
    
    