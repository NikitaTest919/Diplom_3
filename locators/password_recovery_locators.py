from selenium.webdriver.common.by import By

class PasswordRecoveryLocators:
    EMAIL_FIELD = (By.XPATH, "//input[@name='name']")
    RECOVER_BUTTON = (By.XPATH, "//button[text()='Восстановить']")
    TOGGLE_PASSWORD = (By.XPATH, "//button[@type='button']")  # Адаптируй для показа/скрытия
    PASSWORD_FIELD = (By.XPATH, "//input[@type='password']")
    SUCCESS_MESSAGE = (By.XPATH, "//p[text()='Письмо отправлено']")
