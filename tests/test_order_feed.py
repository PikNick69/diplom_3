import allure
from pages.constructor_page import ConstructorPage
from pages.order_feed_page import OrderFeedPage


@allure.suite("Тесты ленты заказов")
class TestOrderFeed:

    @allure.title("При создании нового заказа счётчик 'Выполнено за всё время' увеличивается")
    def test_all_time_counter_increases(self, driver, auth_user):
        constructor = ConstructorPage(driver)
        feed = OrderFeedPage(driver)
        constructor.click_order_feed()
        initial_count = feed.get_all_time_count()
        constructor.click_constructor()
        constructor.drag_bun_to_constructor()
        constructor.drag_sauce_to_constructor()
        constructor.click_place_order()


        constructor.click_order_feed()
        feed.wait_for_all_time_count_increase(initial_count)

        new_count = feed.get_all_time_count()
        assert new_count > initial_count

    @allure.title("При создании нового заказа счётчик 'Выполнено за сегодня' увеличивается")
    def test_today_counter_increases(self, driver, auth_user):
        constructor = ConstructorPage(driver)
        feed = OrderFeedPage(driver)
        constructor.click_order_feed()
        initial_count = feed.get_today_count()
        constructor.click_constructor()
        constructor.drag_bun_to_constructor()
        constructor.drag_sauce_to_constructor()
        constructor.click_place_order()

        constructor.click_order_feed()
        feed.wait_for_today_count_increase(initial_count)

        new_count = feed.get_today_count()
        assert new_count > initial_count

    @allure.title("После оформления заказа его номер появляется в разделе 'В работе'")
    def test_order_number_appears_in_work(self, driver, auth_user):
        constructor = ConstructorPage(driver)
        feed = OrderFeedPage(driver)
        constructor.drag_bun_to_constructor()
        constructor.drag_sauce_to_constructor()
        order_number = int(constructor.create_order_and_get_number())

        constructor.click_order_feed()

        result = feed.wait_for_order_in_work(order_number)
       
        assert result