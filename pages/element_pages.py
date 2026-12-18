
import random
import time
from itertools import count  # Импортируем count (пока в коде не используется)
from tkinter.constants import YES
from xml.etree.ElementTree import Element

from requests import delete
from selenium.common import TimeoutException, \
    ElementNotInteractableException  # Исключение при превышении времени ожидания

# Импортируем локаторы для страниц
from locators.element_page_locators import TextBoxPageLocators, CheckBoxPageLocators, RadioButtonPageLocators, \
    WebTablePageLocators, ButtonsPageLocators

from pages.base_page import BasePage  # Общие методы страниц
from generator.generator import GenerateData  # Генератор тестовых данных


class TextBoxPage(BasePage):  # Наследуем общие методы BasePage
    locators = TextBoxPageLocators  # Локаторы TextBox
    generate = GenerateData()  # Создаём объект генератора данных

    def fill_all_fields(self):
        # Получаем тестовые данные
        fullname = self.generate.full_name
        email = self.generate.email
        current_address = self.generate.current_address
        permanent_address = self.generate.parent_address

        # Заполняем поля формы
        self.element_is_visible(self.locators.FULL_NAME).send_keys(fullname)
        self.element_is_visible(self.locators.EMAIL).send_keys(email)
        self.element_is_visible(self.locators.CURRENT_ADDRESS).send_keys(current_address)
        self.element_is_visible(self.locators.PERMANENT_ADDRESS).send_keys(permanent_address)

        self.element_is_visible(self.locators.SUBMIT).click()  # Отправляем форму

        # Возвращаем введённые данные для дальнейшей проверки
        return fullname, email, current_address, permanent_address


    def check_filled_form(self):
        # Получаем текст результата, отделяя значение после двоеточия
        full_name = self.element_is_visible(self.locators.CREATED_FULL_NAME).text.split(':')[1]
        email = self.element_is_visible(self.locators.CREATED_EMAIL).text.split(':')[1]
        current_address = self.element_is_visible(self.locators.CREATED_CURRENT_ADDRESS).text.split(':')[1]
        permanent_address = self.element_is_visible(self.locators.CREATED_PERMANENT_ADDRESS).text.split(':')[1]

        # Возвращаем данные, отображённые на странице
        return full_name, email, current_address, permanent_address


class CheckBoxPage(BasePage):  # Страница работы с чекбоксами
    locators = CheckBoxPageLocators()  # Создаём объект локаторов

    def open_full_list(self):
        while True:  # Повторяем, пока не перестанут находиться элементы
            try:
                self.element_is_visible(self.locators.OPEN_D_D_D_FILE, timeout=3).click()
            except TimeoutException:
                break  # Прекращаем цикл при таймауте

    def click_random_checkbox(self):
        item_list = self.elements_are_visible(self.locators.ITEM_LIST)  # Получаем список элементов
        count = 16  # Количество кликов

        while count != 0:
            item = item_list[random.randint(1, 15)]  # Выбираем случайный элемент по индексу

            if count > 0:
                self.go_to_element(item)  # Прокручиваем страницу до элемента
                item.click()  # Нажимаем на чекбокс
                count -= 1  # Уменьшаем счётчик кликов
            else:
                break  # Выходим из цикла

    def get_checked_checkboxes(self):
        checked_list = self.elements_are_present(self.locators.CHECKED_ITEMS)  # Получаем отмеченные элементы
        data = []

        for box in checked_list:
            # Ищем название внутри отмеченного элемента
            title_item = box.find_element(*self.locators.TITLE_ITEM)
            data.append(title_item.text)  # Добавляем название в список

        # Очищаем названия и возвращаем список
        return [item.replace(' ', '').replace('.doc', '').lower() for item in data]


    def checked_result(self):
        result_list = self.elements_are_present(self.locators.RESULT)  # Получаем элементы результата
        data_result = []

        for item in result_list:
            data_result.append(item.text)  # Сохраняем текст каждого элемента

        # Очищаем результаты и возвращаем список
        return [item.replace(' ', '').lower() for item in data_result]


class RadioButtonPage(BasePage):
    locators = RadioButtonPageLocators

    def click_radio_button(self):
        elements = self.elements_are_present(self.locators.ALL_RADIO_BUTTON)

        for _ in range(len(elements)):
            random_element = random.choice(elements)
            text = random_element.find_element(*self.locators.BUTTON_NAME).text
            if text != "No":
                random_element.click()
                break
            elements.remove(random_element)

        return text

    def result_radio_button(self):
        try:
            result_is = self.element_is_visible(self.locators.RESULT_RADIO_BUTTON).text
            return result_is
        except TimeoutException:
            return "Элемент не найден"

class WebTablePage(BasePage):
    locators = WebTablePageLocators
    generate = GenerateData()

    def add_new_person(self, count = 1):
        data = []

        for _ in range(count):
            first_name = self.generate.first_name
            last_name = self.generate.last_name
            email = self.generate.email
            age = self.generate.age
            salary = self.generate.salary_person
            department = self.generate.department

            self.element_is_visible(self.locators.ADD_BUTTON).click()
            self.element_is_visible(self.locators.FIRSTNAME_INPUT).send_keys(first_name)
            self.element_is_visible(self.locators.LASTNAME_INPUT).send_keys(last_name)
            self.element_is_visible(self.locators.EMAIL_INPUT).send_keys(email)
            self.element_is_visible(self.locators.AGE_INPUT).send_keys(age)
            self.element_is_visible(self.locators.SALARY_INPUT).send_keys(salary)
            self.element_is_visible(self.locators.DEPARTMENT_INPUT).send_keys(department)
            self.element_is_visible(self.locators.SUBMIT_BUTTON).click()

            data.append(
                f"{first_name} {last_name} {age} {email} {salary} {department}"
            )
        return data

    @staticmethod
    def get_email_from_list(list_values: list):
        emails = []
        for value in list_values:
            split_values = value.split(" ")
            emails.append(split_values[3].strip())

        return emails

    def check_new_added_person(self):
        person_list = self.elements_are_present(self.locators.FULL_PEOPLE_LIST)
        data = []

        for item in person_list:
            data.append(", ".join(item.text.split()))

        return data

    def search_some_person(self, key_word: list):
        found_persons_list = []
        for email in key_word:
            search = self.element_is_visible(self.locators.SEARCH_INPUT)
            search.click()
            search.clear()
            search.send_keys(email)
            result = self.element_is_present(self.locators.FULL_PEOPLE_LIST).text
            found_persons_list.append(result)
            search.clear()

        return found_persons_list

    def check_search_person(self):
        delete_buttons_els = self.elements_are_visible(self.locators.DELETE_BUTTON)
        print(len(delete_buttons_els))
        row_list = []
        for button_el in delete_buttons_els:
            row = button_el.find_element(*self.locators.ROW_PARENT).text
            print(row)
            row_list.append(row)
        return row_list


    def update_person_info(self, email_list):
        age_update_list = []
        for email in email_list:
            search = self.element_is_visible(self.locators.SEARCH_INPUT)
            search.click()
            search.clear()
            search.send_keys(email)
            age_generate = self.generate.age
            self.element_is_visible(self.locators.UPDATE_BUTTON).click()
            self.element_is_visible(self.locators.AGE_INPUT).clear()
            self.element_is_visible(self.locators.AGE_INPUT).send_keys(age_generate)
            self.element_is_visible(self.locators.SUBMIT_BUTTON).click()
            age_update_list.append(age_generate)

        return age_update_list

    def delete_person(self):
        self.element_is_visible(self.locators.DELETE_BUTTON).click()




class ButtonsPage(BasePage):
    locators = ButtonsPageLocators

    def click_on_different_button(self, type_click):
        pass








