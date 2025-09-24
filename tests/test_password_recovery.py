import pytest
import allure
from pages.password_recovery_page import PasswordRecoveryPage

@allure.title("Проверка восстановления пароля")
def test_recovery_password(driver):
    recovery_page = PasswordRecoveryPage(driver)
    recovery_page.open_recovery_page()
    recovery_page.enter_email("test@example.com")
    recovery_page.click_recover_button()
    assert recovery_page.is_recovery_success_message_visible(), "Сообщение об успешном восстановлении не отображается"

@allure.title("Проверка отображения страницы восстановления пароля")
def test_recovery_page_loaded(driver):
    recovery_page = PasswordRecoveryPage(driver)
    recovery_page.open_recovery_page()
    assert recovery_page.is_page_loaded(), "Страница восстановления пароля не загрузилась"
