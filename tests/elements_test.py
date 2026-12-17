import random
import time
from tkinter import Radiobutton

from pages.element_pages import TextBoxPage, CheckBoxPage, RadioButtonPage, WebTablePage


class TestElements:
    class TestTextBox:
        def test_text_box(self,driver):
                text_box_page = TextBoxPage(driver, 'https://demoqa.com/text-box')
                text_box_page.open()
                input_data = text_box_page.fill_all_fields()
                output_data = text_box_page.check_filled_form()
                assert input_data == output_data
                time.sleep(5)


    class TestCheckBox:
        def test_check_box(self,driver):
            check_box_page = CheckBoxPage(driver, 'https://demoqa.com/checkbox')
            check_box_page.open()
            check_box_page.open_full_list()
            check_box_page.click_random_checkbox()
            input_checkbox = check_box_page.get_checked_checkboxes()
            output_checkbox = check_box_page.checked_result()
            assert sorted(input_checkbox) == sorted(output_checkbox), "checkbox have not been selected"

    class TestRadioButton:
        def test_radio_button(self,driver):
            radio_button_page = RadioButtonPage(driver, 'https://demoqa.com/radio-button')
            radio_button_page.open()
            input_radio = radio_button_page.click_radio_button()
            output = radio_button_page.result_radio_button()
            print(input_radio)
            print(output)
            assert input_radio == output

    class TestWebTable:

        def test_web_table_add_person(self,driver):
            web_table_page = WebTablePage(driver, 'https://demoqa.com/webtables')
            web_table_page.open()
            person_add = web_table_page.add_new_person()
            check_person = web_table_page.check_new_added_person()
            print(person_add)
            print(check_person)
            assert person_add[0] in check_person[-1]

        def test_web_table_search_person(self, driver):
            web_table_page = WebTablePage(driver, 'https://demoqa.com/webtables')
            web_table_page.open()
            person = web_table_page.add_new_person()[0]
            n = random.randint(0, 5)
            key_word = person.split(", ")[n]
            web_table_page.search_some_person(key_word)
            table_result = web_table_page.check_search_person()
            assert key_word in table_result

        def test_web_table_update_person_info(self,driver):
            web_table_page = WebTablePage(driver, 'https://demoqa.com/webtables')
            web_table_page.open()
            person = web_table_page.add_new_person()[0]
            n = random.randint(0, 5)
            key_word = person.split(", ")[n]
            web_table_page.search_some_person(key_word)
            age = web_table_page.update_person_info()
            print(age)
            row = web_table_page.check_search_person()
            print(row)
            assert age in row

        def test_web_table_delete_person(self,driver):
            web_table_page = WebTablePage(driver, 'https://demoqa.com/webtables')
            web_table_page.open()
            person = web_table_page.add_new_person()[0]
            n = random.randint(0, 5)
            key_word = person.split(", ")[n]
            web_table_page.search_some_person(key_word)
            web_table_page.delete_person()
            row = web_table_page.check_search_person()
            print(row)
            assert row == []






