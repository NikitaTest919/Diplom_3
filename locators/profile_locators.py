from selenium.webdriver.common.by import By

class ProfileLocators:
    NAME_FIELD = (By.XPATH, "//input[@name='Имя']")
    EMAIL_FIELD = (By.XPATH, "//input[@name='Логин']")
    PASSWORD_FIELD = (By.XPATH, "//input[@name='Пароль']")
    SAVE_BUTTON = (By.XPATH, "//button[text()='Сохранить']")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")
