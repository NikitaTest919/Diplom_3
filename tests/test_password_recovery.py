import pytest
from pages.password_recovery_page import PasswordRecoveryPage
from pages.login_page import LoginPage

class TestPasswordRecovery:
    @pytest.mark.parametrize("driver", ["chrome", "firefox"], indirect=True)
    def test_click_recover_password_link(self, driver):
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.click_recover_password_link()
        
        recovery_page = PasswordRecoveryPage(driver)
        assert recovery_page.is_page_loaded(), "Не перешли на страницу восстановления"

    @pytest.mark.parametrize("driver", ["chrome", "firefox"], indirect=True)
    def test_enter_email_and_recover(self, driver):
        recovery_page = PasswordRecoveryPage(driver)
        recovery_page.open_recovery_page()
        recovery_page.enter_email("test@example.com")
        recovery_page.click_recover_button()
        
        assert recovery_page.is_recovery_success_message_visible(), "Сообщение об успехе не появилось"

    @pytest.mark.parametrize("driver", ["chrome", "firefox"], indirect=True)
    def test_toggle_password_visibility(self, driver):
        recovery_page = PasswordRecoveryPage(driver)
        recovery_page.open_recovery_page()
        recovery_page.click_toggle_password()
        
        assert recovery_page.is_password_field_highlighted(), "Поле не подсвечено"
