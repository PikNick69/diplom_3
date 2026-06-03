import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from pages.base_page import BasePage
from locators.locators import IngredientModalLocators


class IngredientModal(BasePage):

    @allure.step("Проверить видимость модального окна ингредиента")
    def is_modal_visible(self):
        try:
            self.wait_for_visibility(IngredientModalLocators.MODAL)
            return True
        except:
            return False
    
    @allure.step("Проверить что модальное окно закрыто")
    def is_modal_closed(self):
        try:
            self.wait_for_invisibility(IngredientModalLocators.MODAL, timeout=3)
            return True
        except TimeoutException:
            return False

        
    @allure.step("Закрыть модальное окно")
    def close(self):
        close_btn = self.wait.until(EC.element_to_be_clickable(IngredientModalLocators.CLOSE_BTN))
        close_btn.click()

    @allure.step("Ожидать закрытия модального окна")
    def wait_for_close(self):
        self.wait.until(EC.invisibility_of_element_located(IngredientModalLocators.MODAL))

    @allure.step("Получить название ингредиента")
    def get_ingredient_name(self):
        return self.get_text(IngredientModalLocators.INGREDIENT_NAME)