import pytest
import allure
from pages.profile_page import ProfilePage
from pages.login_page import LoginPage

@allure.title("Проверка функционала профиля пользователя")
def test_edit_profile(driver, create_and_delete_user):
    user = create_and_delete_user
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(user["email"], user["password"])

    profile_page = ProfilePage(driver)
    profile_page.open_profile_page()

    new_name = "New Name"
    profile_page.enter_name(new_name)
    profile_page.click_save_button()

    assert profile_page.is_profile_loaded(), "Страница профиля не загрузилась после сохранения"
    assert profile_page.get_name() == new_name, "Имя пользователя не обновилось"

@allure.title("Проверка выхода из профиля")
def test_logout(driver, create_and_delete_user):
    user = create_and_delete_user
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(user["email"], user["password"])

    profile_page = ProfilePage(driver)
    profile_page.open_profile_page()
    profile_page.click_logout_button()

    assert login_page.is_page_loaded(), "Переход на страницу логина после выхода не произошёл"
