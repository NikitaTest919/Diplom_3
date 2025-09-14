from selenium.webdriver.common.by import By

class LoginLocators:
    EMAIL_FIELD = (By.XPATH, "//input[@name='name']")  # Адаптируй под реальный DOM
    PASSWORD_FIELD = (By.XPATH, "//input[@name='Пароль']")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    RECOVER_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")
