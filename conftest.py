import pytest
from selenium import webdriver

@pytest.fixture
def driver():

    # ПОДГОТОВКА
    driver = webdriver.Chrome()
    driver.maximize_window()

    # ПЕРЕДАЧА БРАУЗЕРА В ТЕСТ
    yield driver

    # ЗАВЕРШЕНИЕ
    driver.quit()


