from pages.base_page import BasePage
from locators.profile_locators import ProfileLocators

class ProfilePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://stellarburgers.nomoreparties.site/account/profile"

    def open_profile_page(self):
        self.open_url(self.url)

    def enter_name(self, name):
        self.enter_text(ProfileLocators.NAME_FIELD, name)

    def enter_email(self, email):
        self.enter_text(ProfileLocators.EMAIL_FIELD, email)

    def enter_password(self, password):
        self.enter_text(ProfileLocators.PASSWORD_FIELD, password)

    def click_save_button(self):
        self.click_element(ProfileLocators.SAVE_BUTTON)

    def click_logout_button(self):
        self.click_element(ProfileLocators.LOGOUT_BUTTON)

    def is_profile_loaded(self):
        return self.is_element_visible(ProfileLocators.NAME_FIELD)
