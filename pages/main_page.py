import allure
from pages.base_page import BasePage
from locators.main_locators import MainLocators
from selenium.webdriver.support import expected_conditions as EC  

class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://stellarburgers.nomoreparties.site/"

    @allure.step("Открыть главную страницу")
    def open_main_page(self):
        self.open_url(self.url)

    @allure.step("Кликнуть по вкладке 'Булки'")
    def click_bun_tab(self):
        self.click_element(MainLocators.BUN_TAB)

    @allure.step("Кликнуть по вкладке 'Соусы'")
    def click_sauce_tab(self):
        self.click_element(MainLocators.SAUCE_TAB)

    @allure.step("Кликнуть по вкладке 'Начинки'")
    def click_filling_tab(self):
        self.click_element(MainLocators.FILLING_TAB)

    @allure.step("Перетащить ингредиент '{ingredient_name}' в конструктор")
    def drag_ingredient_to_constructor(self, ingredient_name):
        source = self.wait.until(EC.element_to_be_clickable(
            (MainLocators.INGREDIENT_ITEM[0], MainLocators.INGREDIENT_ITEM[1].format(ingredient_name))
        ))
        target = self.wait.until(EC.element_to_be_clickable(MainLocators.CONSTRUCTOR_AREA))
        self.actions.drag_and_drop(source, target).perform()

    @allure.step("Кликнуть кнопку заказа")
    def click_order_button(self):
        self.click_element(MainLocators.ORDER_BUTTON)

    @allure.step("Проверить, что конструктор загружен")
    def is_constructor_loaded(self):
        return self.is_element_visible(MainLocators.CONSTRUCTOR_AREA)
