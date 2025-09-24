import allure
from pages.base_page import BasePage
from locators.password_recovery_locators import PasswordRecoveryLocators
from selenium.webdriver.support import expected_conditions as EC  

class PasswordRecoveryPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://stellarburgers.nomoreparties.site/forgot-password"

    @allure.step("Открыть страницу восстановления пароля")
    def open_recovery_page(self):
        self.open_url(self.url)

    @allure.step("Ввести email для восстановления: {email}")
    def enter_email(self, email):
        self.enter_text(PasswordRecoveryLocators.EMAIL_FIELD, email)

    @allure.step("Нажать кнопку восстановления пароля")
    def click_recover_button(self):
        self.click_element(PasswordRecoveryLocators.RECOVER_BUTTON)

    @allure.step("Нажать кнопку показать/скрыть пароль")
    def click_toggle_password(self):
        self.click_element(PasswordRecoveryLocators.TOGGLE_PASSWORD)

    @allure.step("Проверить, что сообщение об успешном восстановлении отображается")
    def is_recovery_success_message_visible(self):
        return self.is_element_visible(PasswordRecoveryLocators.SUCCESS_MESSAGE)

    @allure.step("Проверить, что поле пароля выделено")
    def is_password_field_highlighted(self):
        field = self.wait.until(EC.visibility_of_element_located(PasswordRecoveryLocators.PASSWORD_FIELD))
        return "highlighted" in field.get_attribute("class") or field.get_attribute("style") != ""

    @allure.step("Проверить, что страница восстановления пароля загружена")
    def is_page_loaded(self):
        return self.is_element_visible(PasswordRecoveryLocators.EMAIL_FIELD)
