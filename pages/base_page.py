from selenium.webdriver.common import action_chains
# Явные ожидания и готовые условия Selenium
from selenium.webdriver.support.ui import WebDriverWait as wait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    def __init__(self, driver, url):
        self.driver = driver  # Сохраняем браузер
        self.url = url        # Сохраняем URL страницы

    def open(self):
        self.driver.get(self.url)  # Открываем страницу

    # Ожидаем видимость одного элемента
    def element_is_visible(self, locator, timeout=5):
        return wait(self.driver, timeout).until(EC.visibility_of_element_located(locator))

    # Ожидаем видимость всех найденных элементов
    def elements_are_visible(self, locator, timeout=5):
        return wait(self.driver, timeout).until(EC.visibility_of_all_elements_located(locator))

    # Ожидаем появления одного элемента в DOM
    def element_is_present(self, locator, timeout=5):
        return wait(self.driver, timeout).until(EC.presence_of_element_located(locator))

    # Ожидаем появления всех элементов в DOM
    def elements_are_present(self, locator, timeout=5):
        return wait(self.driver, timeout).until(EC.presence_of_all_elements_located(locator))

    # Ожидаем исчезновения элемента или его скрытия
    def element_is_not_visible(self, locator, timeout=5):
        return wait(self.driver, timeout).until(EC.invisibility_of_element_located(locator))

    # Ожидаем, когда элемент станет доступен для клика
    def element_is_clickable(self, locator, timeout=5):
        return wait(self.driver, timeout).until(EC.element_to_be_clickable(locator))

    # Прокручиваем страницу до нужного элемента
    def go_to_element(self, element):
        self.driver.execute_script('arguments[0].scrollIntoView();', element)

    #
    def action_double_click(self):
        pass

    #
    def action_right_click(self):
        pass

