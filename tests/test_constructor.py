import allure
import pytest
from pages.constructor_page import ConstructorPage
from pages.ingredient_modal import IngredientModal


@allure.suite("Тесты конструктора")
class TestConstructor:

    @allure.title("Переход по клику на 'Конструктор'")
    def test_constructor_navigation(self, driver):
        constructor = ConstructorPage(driver)
        constructor.click_order_feed()
        constructor.click_constructor()
        assert constructor.is_on_main_page()

    @allure.title("Переход по клику на 'Лента заказов'")
    def test_order_feed_navigation(self, driver):
        constructor = ConstructorPage(driver)
        constructor.click_order_feed()
        assert constructor.is_on_feed_page()

    @allure.title("Клик на ингредиент открывает всплывающее окно с деталями")
    def test_ingredient_modal_appears(self, driver):
        constructor = ConstructorPage(driver)
        modal = IngredientModal(driver)

        constructor.click_fluorescent_bun()

        assert modal.is_modal_visible()

    @allure.title("Всплывающее окно закрывается кликом по крестику")
    def test_close_ingredient_modal(self, driver):
        constructor = ConstructorPage(driver)
        modal = IngredientModal(driver)

        constructor.click_fluorescent_bun()
        modal.close()
        assert modal.is_modal_closed()


    @allure.title("При добавлении ингредиента в заказ счётчик этого ингредиента увеличивается")
    def test_counter_increments_when_adding_ingredient(self, driver):
        constructor = ConstructorPage(driver)
        constructor.click_bun_tab()

        initial_count = constructor.get_counter_value()

        constructor.drag_bun_to_constructor()

        new_count = constructor.get_counter_value()

        assert new_count > initial_count