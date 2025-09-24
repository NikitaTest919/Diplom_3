import pytest
import allure
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.ingredient_modal import IngredientModal
from locators.main_locators import MainLocators

@allure.title("Проверка переключения вкладок конструктора")
def test_constructor_tabs(driver):
    main_page = MainPage(driver)
    main_page.open_main_page()
    main_page.click_sauce_tab()
    assert main_page.is_element_visible(MainLocators.SAUCE_TAB), "Вкладка не активна"

@allure.title("Проверка перетаскивания ингредиента в конструктор")
def test_drag_ingredient(driver, create_and_delete_user):
    user = create_and_delete_user
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(user["email"], user["password"])

    main_page = MainPage(driver)
    main_page.open_main_page()
    main_page.drag_ingredient_to_constructor("Краторная булка N-200i")

    assert main_page.is_constructor_loaded(), "Ингредиент не добавлен"

@allure.title("Проверка открытия модального окна ингредиента")
def test_ingredient_modal(driver):
    main_page = MainPage(driver)
    main_page.open_main_page()

    ingredient_modal = IngredientModal(driver)
    ingredient_modal.click_ingredient("Краторная булка N-200i")

    assert ingredient_modal.is_modal_visible(), "Модальное окно не открылось"
