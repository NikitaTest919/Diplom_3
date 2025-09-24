import allure
from pages.base_page import BasePage
from locators.login_locators import LoginLocators

class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://stellarburgers.nomoreparties.site/login"

    @allure.step("Открыть страницу логина")
    def open_login_page(self):
        self.open_url(self.url)

    @allure.step("Ввести email: {email}")
    def enter_email(self, email):
        self.enter_text(LoginLocators.EMAIL_FIELD, email)

    @allure.step("Ввести пароль")
    def enter_password(self, password):
        self.enter_text(LoginLocators.PASSWORD_FIELD, password)

    @allure.step("Кликнуть кнопку входа")
    def click_login_button(self):
        self.click_element(LoginLocators.LOGIN_BUTTON)

    @allure.step("Выполнить вход с email: {email}")
    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login_button()

    @allure.step("Кликнуть ссылку восстановления пароля")
    def click_recover_password_link(self):
        self.click_element(LoginLocators.RECOVER_PASSWORD_LINK)

    @allure.step("Проверить, что страница логина загружена")
    def is_page_loaded(self):
        return self.is_element_visible(LoginLocators.LOGIN_BUTTON)
