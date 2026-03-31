import allure
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.locators import ConstructorLocators, IngredientModalLocators, OrderModalLocators
from urls import CONSTRUCTOR_URL, FEED_URL


class ConstructorPage(BasePage):

    @allure.step("Кликнуть на 'Конструктор'")
    def click_constructor(self):
        self.click(ConstructorLocators.CONSTRUCTOR_BTN)

    @allure.step("Кликнуть на 'Лента заказов'")
    def click_order_feed(self):
        self.click(ConstructorLocators.ORDER_FEED_BTN)
        self.wait.until(
            EC.visibility_of_element_located(ConstructorLocators.ORDER_FEED_BTN)
        )

    @allure.step("Переключиться на вкладку 'Булки'")
    def click_bun_tab(self):
        self.click(ConstructorLocators.BUN_TAB)

    @allure.step("Переключиться на вкладку 'Соусы'")
    def click_sauce_tab(self):
        self.click(ConstructorLocators.SAUCE_TAB)

    @allure.step("Переключиться на вкладку 'Начинки'")
    def click_filling_tab(self):
        self.click(ConstructorLocators.FILLING_TAB)

    @allure.step("Кликнуть на флюоресцентную булку")
    def click_fluorescent_bun(self):
        self.click(ConstructorLocators.FLUORESCENT_BUN)
        self.wait.until(
            EC.visibility_of_element_located(IngredientModalLocators.MODAL)
        )

    @allure.step("Перетащить булку в конструктор")
    def drag_bun_to_constructor(self):
        self.click_bun_tab()
        self.drag_and_drop(
            ConstructorLocators.FLUORESCENT_BUN,
            ConstructorLocators.BUN_DROP_ZONE
        )
        self.wait.until(
            EC.presence_of_element_located(ConstructorLocators.BUN_DROP_ZONE)
        )

    @allure.step("Перетащить соус в конструктор")
    def drag_sauce_to_constructor(self):
        self.click_sauce_tab()
        self.drag_and_drop(
            ConstructorLocators.SPICY_SAUCE,
            ConstructorLocators.INGREDIENT_DROP_ZONE
        )

    @allure.step("Кликнуть на ингредиент (открыть модальное окно)")
    def click_ingredient(self):
        self.click_sauce_tab()
        self.click(ConstructorLocators.ANY_INGREDIENT)
        self.wait.until(
            EC.visibility_of_element_located(IngredientModalLocators.MODAL)
        )

    @allure.step("Получить значение счётчика")
    def get_counter_value(self):
        try:
            counters = self.find_elements(ConstructorLocators.COUNTER_NUMBER)
            if counters:
                return int(counters[0].text)
            return 0
        except:
            return 0
        
        
    @allure.step("Нажать 'Оформить заказ'")
    def click_place_order(self):
        self.click(ConstructorLocators.PLACE_ORDER_BTN)
        self.wait.until(
            EC.presence_of_element_located(OrderModalLocators.CLOSE_BTN)
        )
    @allure.step("Проверка нахождения на главной странице")
    def is_on_main_page(self):
        return self.get_current_url() == CONSTRUCTOR_URL
    
    @allure.step("Проверка нахождения в ленте заказов")
    def is_on_feed_page(self):
        return self.get_current_url() == FEED_URL


    @allure.step("Создать заказ и получить номер")
    def create_order_and_get_number(self):
        self.click(ConstructorLocators.PLACE_ORDER_BTN)
        number_element = self.wait.until(
            EC.visibility_of_element_located(OrderModalLocators.ORDER_NUMBER)
        )
        self.wait.until(
            lambda driver: number_element.text != "9999" and number_element.text.isdigit()
        )
        order_number = number_element.text
        close_btn = self.wait.until(
        EC.element_to_be_clickable(OrderModalLocators.CLOSE_BTN)
    )
        self.click(close_btn)
        return order_number
    