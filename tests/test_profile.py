import pytest
from pages.profile_page import ProfilePage
from pages.login_page import LoginPage

class TestProfile:
    @pytest.mark.parametrize("driver", ["chrome", "firefox"], indirect=True)
    def test_open_profile_page(self, driver, create_and_delete_user):
        user = create_and_delete_user
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.login(user["email"], user["password"])
        
        profile_page = ProfilePage(driver)
        profile_page.open_profile_page()
        assert profile_page.is_profile_loaded(), "Личный кабинет не загрузился"

    @pytest.mark.parametrize("driver", ["chrome", "firefox"], indirect=True)
    def test_edit_profile(self, driver, create_and_delete_user):
        user = create_and_delete_user
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.login(user["email"], user["password"])
        
        profile_page = ProfilePage(driver)
        profile_page.open_profile_page()
        profile_page.enter_name("NewName")
        profile_page.click_save_button()
        
        assert profile_page.get_text(ProfilePage.NAME_FIELD) == "NewName", "Имя не изменилось"

    @pytest.mark.parametrize("driver", ["chrome", "firefox"], indirect=True)
    def test_logout(self, driver, create_and_delete_user):
        user = create_and_delete_user
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.login(user["email"], user["password"])
        
        profile_page = ProfilePage(driver)
        profile_page.open_profile_page()
        profile_page.click_logout_button()
        
        assert login_page.is_page_loaded(), "Не вернулись на страницу логина"
