from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class BookFlight(BasePage):
    from_label = (By.XPATH, '(//div[@class="flex-1 h-full flex flex-col justify-center px-15 py-10 "])[1]')
    from_input = (By.XPATH, '(//input[contains(@class, "outline-none w-full bg-transparent placeholder:text-disabled pt-3")])[1]')
    from_suggestion = (By.XPATH, '(//div[@role="listitem"])[5]')
    to_input = (By.XPATH, '(//input[contains(@class, "outline-none")])[2]')
    to_suggestion = (By.XPATH, '(//div[@role="listitem"])[14]')
    return_date_input = (By.XPATH, '(//div[@class="flex-1 h-full flex flex-col justify-center px-15 py-10 "])[4]')
    return_date = (By.XPATH, '//button[@type="button"][30]')
    adult = (By.XPATH, '//button[@data-testid="2"][1]')
    special_offer = (By.XPATH, '//span[text()="Student"]')
    search_btn = (By.XPATH, '//button[text()="Search"]')

    def __init__(self, driver):
        super().__init__(driver)

    def click_from(self):
        self.click_element(self.from_label)

    def from_place_text(self, from_place):
        self.action_enter_text(self.from_input, from_place)

    def select_from(self):
        self.click_element(self.from_suggestion)

    def to_place_text(self, to_place):
        self.action_enter_text(self.to_input, to_place)

    def select_to(self):
        self.click_element(self.to_suggestion)

    def click_return_date(self):
        self.click_element(self.return_date_input)

    def select_return_date(self):
        self.click_element(self.return_date)

    def select_adult(self):
        self.click_element(self.adult)

    def special_offer_student(self):
        self.click_element(self.special_offer)

    def click_search(self):
        self.click_element(self.search_btn)
