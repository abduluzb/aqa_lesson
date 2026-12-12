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
    # OPEN_HOME_FILE = (By.XPATH, "//*[@class='rc-tree-treenode rc-tree-treenode-switcher-close rc-tree-treenode-selected rc-tree-treenode-leaf-last']/span[2]")
    # CLOSE_HOME_FILE = (By.XPATH, "//*[@class='rc-tree-treenode rc-tree-treenode-switcher-open rc-tree-treenode-selected rc-tree-treenode-leaf-last']/span[2]")
    OPEN_D_D_D_FILE = (By.XPATH, "//*[contains(@class, 'c-tree-switcher_close')]")
    # OPEN_DOCUMENTS_WORK_OFFICE = (By.XPATH, "//*[contains(@class, 'c-tree-switcher_close')]") #временнный
    ITEM_LIST = (By.XPATH, "//*[@class = 'rc-tree-checkbox']")
    CHECKED_ITEMS = (By.XPATH, "//*[contains(@class, 'rc-tree-treenode-checkbox-checked')]")
    TITLE_ITEM = (By.XPATH, ".//*[contains(@class, 'rc-tree-title')]")
    RESULT = (By.XPATH, "//*[@class = 'text-success']")

class RadioButtonPageLocators:
    BUTTON_NAME = (By.XPATH, ".//label")
    ALL_RADIO_BUTTON = (By.XPATH, "//*[@class='col-auto form-check']")
    RESULT_RADIO_BUTTON = (By.XPATH, "//*[@class = 'text-success']")

    # TEXT_YES_BUTTON = (By.XPATH, '//*[@class=form-check-label'][@for = 'yesRadio']')
