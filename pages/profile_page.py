import allure
from pages.base_page import BasePage
from locators.profile_locators import ProfileLocators

class ProfilePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://stellarburgers.nomoreparties.site/account/profile"

    @allure.step("Открыть страницу профиля")
    def open_profile_page(self):
        self.open_url(self.url)

    @allure.step("Ввести имя пользователя: {name}")
    def enter_name(self, name):
        self.enter_text(ProfileLocators.NAME_FIELD, name)

    @allure.step("Ввести email пользователя: {email}")
    def enter_email(self, email):
        self.enter_text(ProfileLocators.EMAIL_FIELD, email)

    @allure.step("Ввести пароль пользователя")
    def enter_password(self, password):
        self.enter_text(ProfileLocators.PASSWORD_FIELD, password)

    @allure.step("Нажать кнопку сохранить изменения")
    def click_save_button(self):
        self.click_element(ProfileLocators.SAVE_BUTTON)

    @allure.step("Нажать кнопку выхода из профиля")
    def click_logout_button(self):
        self.click_element(ProfileLocators.LOGOUT_BUTTON)

    @allure.step("Проверить, что страница профиля загружена")
    def is_profile_loaded(self):
        return self.is_element_visible(ProfileLocators.NAME_FIELD)

    @allure.step("Получить текущее имя пользователя")
    def get_name(self):
        return self.get_text(ProfileLocators.NAME_FIELD)
