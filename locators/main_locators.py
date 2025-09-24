from selenium.webdriver.common.by import By

class MainLocators:
    BUN_TAB = (By.XPATH, "//div[text()='Булки']")
    SAUCE_TAB = (By.XPATH, "//div[text()='Соусы']")
    FILLING_TAB = (By.XPATH, "//div[text()='Начинки']")
    CONSTRUCTOR_AREA = (By.XPATH, "//div[@class='constructor-area']")  # Адаптируй
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    INGREDIENT_ITEM = (By.XPATH, "//div[contains(@class, 'ingredient-item') and .//p[text()='{}']]")  # Форматируй с именем
