import allure
from pages.base_page import BasePage
from locators.order_feed_locators import OrderFeedLocators

class OrderFeedPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://stellarburgers.nomoreparties.site/feed"

    @allure.step("Открыть страницу ленты заказов")
    def open_order_feed_page(self):
        self.open_url(self.url)

    @allure.step("Кликнуть заказ с ID: {order_id} в ленте")
    def click_order_in_feed(self, order_id):
        locator = (OrderFeedLocators.ORDER_ITEM[0], OrderFeedLocators.ORDER_ITEM[1].format(order_id))
        self.click_element(locator)

    @allure.step("Получить статус заказа с ID: {order_id}")
    def get_order_status(self, order_id):
        locator = (OrderFeedLocators.ORDER_STATUS[0], OrderFeedLocators.ORDER_STATUS[1].format(order_id))
        return self.get_text(locator)

    @allure.step("Проверить, что лента заказов загружена")
    def is_feed_loaded(self):
        return self.is_element_visible(OrderFeedLocators.ORDER_FEED_LIST)
