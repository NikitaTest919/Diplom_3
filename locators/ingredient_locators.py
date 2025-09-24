from selenium.webdriver.common.by import By

class IngredientLocators:
    MODAL_WINDOW = (By.XPATH, "//div[@class='modal']")
    INGREDIENT_NAME = (By.XPATH, "//h3[@class='modal-title']")
    CLOSE_MODAL_BUTTON = (By.XPATH, "//button[@class='close-modal']")
