import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.locators import AuthPageLocators
from urls import LOGIN_URL, REGISTER_URL, CONSTRUCTOR_URL, ACCOUNT_URL


class AuthPage(BasePage):
    """Класс для работы с авторизацией"""

    @allure.step("Зарегистрировать пользователя")
    def register(self, user_data):
        """Регистрация нового пользователя"""
        self.driver.get(REGISTER_URL)
        
        name_input = self.wait.until(
            EC.visibility_of_element_located(AuthPageLocators.REGISTER_NAME_INPUT)
        )
        name_input.send_keys(user_data["name"])
        email_input = self.driver.find_element(*AuthPageLocators.REGISTER_EMAIL_INPUT)
        email_input.send_keys(user_data["email"])
        
        password_input = self.driver.find_element(*AuthPageLocators.REGISTER_PASSWORD_INPUT)
        password_input.send_keys(user_data["password"])
        
        register_btn = self.driver.find_element(*AuthPageLocators.REGISTER_BTN)
        register_btn.click()

    @allure.step("Ожидать перехода на страницу логина после регистрации")
    def wait_for_login_page(self):
        """Ожидает перехода на страницу логина"""
        self.wait.until(
            EC.url_to_be(LOGIN_URL)
        )

    @allure.step("Выполнить вход в аккаунт")
    def login(self, user_data):
        """Вход в аккаунт"""
        email_input = self.wait.until(
            EC.visibility_of_element_located(AuthPageLocators.LOGIN_EMAIL_INPUT)
        )
        email_input.send_keys(user_data["email"])
        
        password_input = self.driver.find_element(*AuthPageLocators.LOGIN_PASSWORD_INPUT)
        password_input.send_keys(user_data["password"])
        
        login_btn = self.driver.find_element(*AuthPageLocators.LOGIN_BTN)
        login_btn.click()


    @allure.step("Ожидать перехода на главную страницу после входа")
    def wait_for_main_page(self):
        """Ожидает перехода на главную страницу"""
        self.wait.until(
            EC.url_to_be(CONSTRUCTOR_URL)
        )

    @allure.step("Выполнить выход из аккаунта")
    def logout(self):
        """Выход из аккаунта"""
        self.driver.get(ACCOUNT_URL)
        
        logout_btn = self.wait.until(
            EC.element_to_be_clickable(AuthPageLocators.ACCOUNT_LOGOUT_BTN)
        )
        self.click_js(AuthPageLocators.ACCOUNT_LOGOUT_BTN)
        
        self.wait.until(
            EC.url_to_be(LOGIN_URL)
        )


    @allure.step("Полная регистрация и вход пользователя")
    def register_and_login(self, user_data):
        """Полный цикл регистрации и входа"""
        self.register(user_data)
        self.wait_for_login_page()
        self.login(user_data)
        self.wait_for_main_page()