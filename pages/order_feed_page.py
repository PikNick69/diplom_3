import allure
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.locators import OrderFeedLocators
import time
import re


class OrderFeedPage(BasePage):

    @allure.step("Получить количество заказов за всё время")
    def get_all_time_count(self):
        # Ждём, пока элемент счётчика появится и станет видимым
        element = self.wait.until(
            EC.visibility_of_element_located(OrderFeedLocators.ALL_TIME_COUNTER)
        )
        return int(element.text)
    
    @allure.step("Получить количество заказов за сегодня")
    def get_today_count(self):
        element = self.wait.until(
            EC.visibility_of_element_located(OrderFeedLocators.TODAY_COUNTER)
        )
        return int(element.text)

        
    @allure.step("Ожидать увеличения счётчика 'Выполнено за всё время'")
    def wait_for_all_time_count_increase(self, initial_count):
        self.wait.until(
            lambda driver: self.get_all_time_count() > initial_count
        )

    @allure.step("Ожидать увеличения счётчика 'Выполнено за сегодня'")
    def wait_for_today_count_increase(self, initial_count):
        self.wait.until(
            lambda driver: self.get_today_count() > initial_count
        )

    @allure.step("Получить номера заказов в работе")
    def get_orders_in_work(self):
        try:
            self.wait.until(
                EC.presence_of_element_located(OrderFeedLocators.ORDERS_IN_WORK_LIST)
            )
            elements = self.find_elements(OrderFeedLocators.ORDERS_IN_WORK)
            numbers = []
            for el in elements:
                text = el.text
                digits = re.findall(r'\d+', text)
                if digits:
                    numbers.append(digits[0])
            return numbers
        except Exception as e:
            print(f"Ошибка при получении заказов в работе: {e}")
            return []

    @allure.step("Ожидать появления номера заказа в разделе 'В работе'")
    def wait_for_order_in_work(self, order_number):
        target = str(order_number).lstrip('0')
        
        start_time = time.time()
        while time.time() - start_time < 15:
            orders = self.get_orders_in_work()
            orders_normalized = [order.lstrip('0') for order in orders]
            
            if target in orders_normalized:
                return True
        
        return False