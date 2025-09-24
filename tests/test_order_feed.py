import pytest
import allure
from pages.order_feed_page import OrderFeedPage
from pages.login_page import LoginPage

@allure.title("Проверка открытия ленты заказов")
def test_open_order_feed(driver):
    order_feed_page = OrderFeedPage(driver)
    order_feed_page.open_order_feed_page()
    assert order_feed_page.is_feed_loaded(), "Лента заказов не загрузилась"

@allure.title("Проверка открытия заказа из ленты заказов")
def test_click_order_in_feed(driver, create_and_delete_user):
    user = create_and_delete_user
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(user["email"], user["password"])

    order_feed_page = OrderFeedPage(driver)
    order_feed_page.open_order_feed_page()

    order_id = "12345"  # Замените на актуальный ID или параметризуйте тест
    order_feed_page.click_order_in_feed(order_id)
    status = order_feed_page.get_order_status(order_id)
    assert status is not None, "Статус заказа не получен"
