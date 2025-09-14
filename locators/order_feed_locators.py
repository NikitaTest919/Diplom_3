from selenium.webdriver.common.by import By

class OrderFeedLocators:
    ORDER_FEED_LIST = (By.XPATH, "//ul[@class='order-list']")
    ORDER_ITEM = (By.XPATH, "//li[contains(@class, 'order-item') and @data-order-id='{}']")
    ORDER_STATUS = (By.XPATH, "//li[contains(@class, 'order-item') and @data-order-id='{}']//span[@class='status']")
