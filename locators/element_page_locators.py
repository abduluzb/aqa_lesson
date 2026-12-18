from xml.etree.ElementPath import xpath_tokenizer

from selenium.webdriver.common.by import By

class TextBoxPageLocators:
    #form fields
    FULL_NAME = (By.XPATH, "//*[@id = 'userName']")
    EMAIL = (By.XPATH, "//*[@id = 'userEmail']")
    CURRENT_ADDRESS = (By.XPATH, "//*[@id = 'currentAddress']")
    PERMANENT_ADDRESS = (By.XPATH, "//*[@id = 'permanentAddress']")
    SUBMIT = (By.XPATH, "//*[@id = 'submit']")

    #created form
    CREATED_FULL_NAME = (By.XPATH, "//*[@id = 'name']")
    CREATED_EMAIL = (By.XPATH, "//*[@id = 'email']")
    CREATED_CURRENT_ADDRESS = (By.XPATH, "//p[@id = 'currentAddress']")
    CREATED_PERMANENT_ADDRESS = (By.XPATH, "//p[@id = 'permanentAddress']")

class CheckBoxPageLocators:
    #open file
    OPEN_D_D_D_FILE = (By.XPATH, "//*[contains(@class, 'c-tree-switcher_close')]")
    ITEM_LIST = (By.XPATH, "//*[@class = 'rc-tree-checkbox']")
    CHECKED_ITEMS = (By.XPATH, "//*[contains(@class, 'rc-tree-treenode-checkbox-checked')]")
    TITLE_ITEM = (By.XPATH, ".//*[contains(@class, 'rc-tree-title')]")
    RESULT = (By.XPATH, "//*[@class = 'text-success']")

class RadioButtonPageLocators:
    BUTTON_NAME = (By.XPATH, ".//label")
    ALL_RADIO_BUTTON = (By.XPATH, "//*[@class='col-auto form-check']")
    RESULT_RADIO_BUTTON = (By.XPATH, "//*[@class = 'text-success']")

class WebTablePageLocators:
    #add_person
    ADD_BUTTON =(By.XPATH, "//*[@id='addNewRecordButton']")
    FIRSTNAME_INPUT =(By.XPATH, "//*[@id='firstName']")
    LASTNAME_INPUT =(By.XPATH, "//*[@id='lastName']")
    EMAIL_INPUT =(By.XPATH, "//*[@id='userEmail']")
    AGE_INPUT =(By.XPATH, "//*[@id='age']")
    SALARY_INPUT =(By.XPATH, "//*[@id='salary']")
    DEPARTMENT_INPUT =(By.XPATH, "//*[@id='department']")
    SUBMIT_BUTTON = (By.XPATH, "//*[@id='submit']")

    #tables
    FULL_PEOPLE_LIST = (By.XPATH, "//tbody/tr")
    DELETE_BUTTON = (By.XPATH, "//*[@title = 'Delete']")
    ROW_PARENT = (By.XPATH, ".//ancestor::tr") #name
    #search
    SEARCH_INPUT = (By.XPATH, "//*[@id='searchBox']")

    #update
    UPDATE_BUTTON = (By.XPATH, "//*[@title = 'Edit']")

class ButtonsPageLocators:
    DOUBLE_CLICK = (By.XPATH, "//*[@id='doubleClickBtn']")
    RIGHT_CLICK_BUTTON = (By.XPATH, "//*[@id='rightClickBtn']")
    CLICK_ME_BUTTON = (By.XPATH, "//*[@id='P2L6K']")

    #result
    SUCCESS_DOUBLE = (By.XPATH, "//*[@id = 'doubleClickMessage']")
    SUCCESS_RIGHT = (By.XPATH, "//*[@id = 'rightClickMessage']")
    SUCCESS_CLICK_ME = (By.XPATH, "//*[@id = 'dynamicClickMessage']")
