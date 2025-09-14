from pages.base_page import BasePage
from locators.password_recovery_locators import PasswordRecoveryLocators
from selenium.webdriver.support import expected_conditions as EC  

class PasswordRecoveryPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://stellarburgers.nomoreparties.site/forgot-password"

    def open_recovery_page(self):
        self.open_url(self.url)

    def enter_email(self, email):
        self.enter_text(PasswordRecoveryLocators.EMAIL_FIELD, email)

    def click_recover_button(self):
        self.click_element(PasswordRecoveryLocators.RECOVER_BUTTON)

    def click_toggle_password(self):
        self.click_element(PasswordRecoveryLocators.TOGGLE_PASSWORD)

    def is_recovery_success_message_visible(self):
        return self.is_element_visible(PasswordRecoveryLocators.SUCCESS_MESSAGE)

    def is_password_field_highlighted(self):
        # Проверяем класс или стиль поля (адаптируй под реальный сайт)
        field = self.wait.until(EC.visibility_of_element_located(PasswordRecoveryLocators.PASSWORD_FIELD))
        return "highlighted" in field.get_attribute("class") or field.get_attribute("style") != ""

    def is_page_loaded(self):
        return self.is_element_visible(PasswordRecoveryLocators.EMAIL_FIELD)
