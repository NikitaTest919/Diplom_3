import allure
from pages.base_page import BasePage
from locators.ingredient_locators import IngredientLocators

class IngredientModal(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Клик по ингредиенту")
    def click_ingredient(self, ingredient_name):
        locator = (IngredientLocators.INGREDIENT_ITEM[0], IngredientLocators.INGREDIENT_ITEM[1].format(ingredient_name))
        self.click_element(locator)

    @allure.step("Закрытие модального окна ингредиента")
    def close_modal(self):
        self.click_element(IngredientLocators.CLOSE_MODAL_BUTTON)

    @allure.step("Получение названия ингредиента")
    def get_ingredient_name(self):
        return self.get_text(IngredientLocators.INGREDIENT_NAME)

    @allure.step("Проверка видимости модального окна ингредиента")
    def is_modal_visible(self):
        return self.is_element_visible(IngredientLocators.MODAL_WINDOW)
