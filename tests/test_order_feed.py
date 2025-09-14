import pytest
from pages.order_feed_page import OrderFeedPage
from pages.login_page import LoginPage

class TestOrderFeed:
    @pytest.mark.parametrize("driver", ["chrome", "firefox"], indirect=True)
    def test_open_order_feed(self, driver):
        order_feed_page = OrderFeedPage(driver)
        order_feed_page.open_order_feed_page()
        
        assert order_feed_page.is_feed_loaded(), "Лента заказов не загрузилась"

    @pytest.mark.parametrize("driver", ["chrome", "firefox"], indirect=True)
    def test_click_order_in_feed(self, driver, create_and_delete_user):
        user = create_and_delete_user
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.login(user["email"], user["password"])
        
        order_feed_page = OrderFeedPage(driver)
        order_feed_page.open_order_feed_page()
        order_feed_page.click_order_in_feed("12345")  # Замени на реальный ID
        
        assert order_feed_page.is_element_visible(OrderFeedPage.ORDER_STATUS), "Заказ не открылся"
