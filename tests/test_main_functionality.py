import pytest
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.ingredient_modal import IngredientModal
from locators.main_locators import MainLocators

class TestMainFunctionality:
    @pytest.mark.parametrize("driver", ["chrome", "firefox"], indirect=True)
    def test_constructor_tabs(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.click_sauce_tab()
        
        assert main_page.is_element_visible(MainLocators.SAUCE_TAB), "Вкладка не активна"

    @pytest.mark.parametrize("driver", ["chrome", "firefox"], indirect=True)
    def test_drag_ingredient(self, driver, create_and_delete_user):
        user = create_and_delete_user
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.login(user["email"], user["password"])
        
        main_page = MainPage(driver)
        main_page.open_main_page()
        ingredient_locator = (MainLocators.INGREDIENT_ITEM[0], MainLocators.INGREDIENT_ITEM[1].format("Краторная булка N-200i"))
        main_page.drag_ingredient_to_constructor(ingredient_locator)
        
        assert main_page.is_constructor_loaded(), "Ингредиент не добавлен"

    @pytest.mark.parametrize("driver", ["chrome", "firefox"], indirect=True)
    def test_ingredient_modal(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        ingredient_locator = (MainLocators.INGREDIENT_ITEM[0], MainLocators.INGREDIENT_ITEM[1].format("Краторная булка N-200i"))
        
        ingredient_modal = IngredientModal(driver)
        ingredient_modal.click_ingredient(ingredient_locator)
        
        assert ingredient_modal.is_modal_visible(), "Модальное окно не открылось"
