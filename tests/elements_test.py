import time
from tkinter import Radiobutton

from pages.element_pages import TextBoxPage, CheckBoxPage,RadioButtonPage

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






