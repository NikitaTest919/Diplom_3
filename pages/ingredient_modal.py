from pages.base_page import BasePage
from locators.ingredient_locators import IngredientLocators

class IngredientModal(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def click_ingredient(self, ingredient_locator):
        self.click_element(ingredient_locator)

    def close_modal(self):
        self.click_element(IngredientLocators.CLOSE_MODAL_BUTTON)

    def get_ingredient_name(self):
        return self.get_text(IngredientLocators.INGREDIENT_NAME)

    def is_modal_visible(self):
        return self.is_element_visible(IngredientLocators.MODAL_WINDOW)
