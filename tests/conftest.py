import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
import requests
import uuid

BASE_URL = "https://stellarburgers.nomoreparties.site/api"

@pytest.fixture(params=["chrome", "firefox"], scope="function")
def driver(request):
    if request.param == "chrome":
        driver = webdriver.Chrome(ChromeDriverManager().install())
    elif request.param == "firefox":
        driver = webdriver.Firefox(GeckoDriverManager().install())
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture(scope="function")
def create_and_delete_user():
    email = f"test-{uuid.uuid4()}@yandex.ru"
    password = "password123"
    name = "TestUser"
    response = requests.post(f"{BASE_URL}/auth/register", json={
        "email": email, "password": password, "name": name
    })
    assert response.status_code == 200
    user_data = response.json()
    access_token = user_data["accessToken"]
    
    yield {"email": email, "password": password, "access_token": access_token}
    
    # Удаление пользователя (если API поддерживает)
    headers = {"Authorization": access_token}
    requests.delete(f"{BASE_URL}/auth/user", headers=headers)
