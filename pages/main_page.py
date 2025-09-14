from pages.base_page import BasePage
from locators.main_locators import MainLocators
from selenium.webdriver.support import expected_conditions as EC  

class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://stellarburgers.nomoreparties.site/"

    def open_main_page(self):
        self.open_url(self.url)

    def click_bun_tab(self):
        self.click_element(MainLocators.BUN_TAB)

    def click_sauce_tab(self):
        self.click_element(MainLocators.SAUCE_TAB)

    def click_filling_tab(self):
        self.click_element(MainLocators.FILLING_TAB)

    def drag_ingredient_to_constructor(self, ingredient_locator):
        source = self.wait.until(EC.element_to_be_clickable(ingredient_locator))
        target = self.wait.until(EC.element_to_be_clickable(MainLocators.CONSTRUCTOR_AREA))
        self.actions.drag_and_drop(source, target).perform()

    def click_order_button(self):
        self.click_element(MainLocators.ORDER_BUTTON)

    def is_constructor_loaded(self):
        return self.is_element_visible(MainLocators.CONSTRUCTOR_AREA)
