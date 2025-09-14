# Diplom_3

Проект для UI-тестирования веб-приложения Stellar Burgers с использованием Selenium, Page Object Model, pytest и Allure.

## Установка
1. Установите зависимости: `pip install -r requirements.txt`
2. Запустите тесты: `pytest --alluredir=allure-results`

## Структура
- `pages/`: Page Object классы
- `locators/`: Локаторы
- `tests/`: Тесты с разделением по тематике

Тесты проверяют восстановление пароля, личный кабинет, основной функционал и ленту заказов в Chrome и Firefox.
