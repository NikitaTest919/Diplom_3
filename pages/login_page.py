from pages.base_page import BasePage
from locators.login_locators import LoginLocators

class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://stellarburgers.nomoreparties.site/login"

    def open_login_page(self):
        self.open_url(self.url)

    def enter_email(self, email):
        self.enter_text(LoginLocators.EMAIL_FIELD, email)

    def enter_password(self, password):
        self.enter_text(LoginLocators.PASSWORD_FIELD, password)

    def click_login_button(self):
        self.click_element(LoginLocators.LOGIN_BUTTON)

    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login_button()

    def click_recover_password_link(self):
        self.click_element(LoginLocators.RECOVER_PASSWORD_LINK)

    def is_page_loaded(self):
        return self.is_element_visible(LoginLocators.LOGIN_BUTTON)
