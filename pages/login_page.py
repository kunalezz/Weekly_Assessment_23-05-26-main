from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class LoginPage(BasePage):
    login_btn = (By.XPATH, '(//button[text()="Log in/Sign up"])[1]')
    sign_with_google = (By.XPATH, '//span[text()="Sign in with Google"]')
    enter_email = (By.XPATH, '//input[@type="email"]')
    email_next_btn = (By.XPATH, '//span[text()="Next"]')
    enter_passwd = (By.XPATH, '//input[@type="password"]')
    passwd_next_btn = (By.XPATH, '//span[text()="Next"]')

    def __init__(self, driver):
        super().__init__(driver)

    def click_login(self):
        self.click_element(self.login_btn)

    def click_google(self):
        self.click_element(self.sign_with_google)

    def switch_to_latest_window(self):
        self.switch_latest_handle()

    def enter_text_gmail(self, enter_email):
        self.action_enter_text(self.enter_email, enter_email)

    def click_next(self):
        self.click_element(self.email_next_btn)

    def enter_text_passwd(self, enter_passwd):
        self.action_enter_text(self.enter_passwd, enter_passwd)

    def click_passwd_next(self):
        self.click_element(self.passwd_next_btn)