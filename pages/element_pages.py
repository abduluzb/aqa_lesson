from locators.element_page_locators import TextBoxPageLocators
from pages.base_page import BasePage
from generator.generator import GenerateData


class TextBoxPage(BasePage):
    locators = TextBoxPageLocators
    generate = GenerateData()

    def fill_all_fields(self):
        fullname = self.generate.full_name
        email = self.generate.email
        current_address = self.generate.current_address
        permanent_address = self.generate.parent_address
        self.element_is_visible(self.locators.FULL_NAME).send_keys(fullname)
        self.element_is_visible(self.locators.EMAIL).send_keys(email)
        self.element_is_visible(self.locators.CURRENT_ADDRESS).send_keys(current_address)
        self.element_is_visible(self.locators.PERMANENT_ADDRESS).send_keys(permanent_address)
        self.element_is_visible(self.locators.SUBMIT).click()
        return fullname,email, current_address,permanent_address


    def check_filled_form(self):
        full_name =  self.element_is_visible(self.locators.CREATED_FULL_NAME).text.split(':')[1]
        email =  self.element_is_visible(self.locators.CREATED_EMAIL).text.split(':')[1]
        current_address =  self.element_is_visible(self.locators.CREATED_CURRENT_ADDRESS).text.split(':')[1]
        permanent_address =  self.element_is_visible(self.locators.CREATED_PERMANENT_ADDRESS).text.split(':')[1]
        return full_name,email,current_address,permanent_address