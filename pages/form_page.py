from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class FormPage:
    URL = "https://httpbin.org/forms/post"

    NAME_INPUT = (By.XPATH, "//input[@name ='custname']")
    EMAIL_INPUT = (By.XPATH, "//input[@name ='custemail']")
    SUBMIT_BTN = (By.XPATH, "//button[text()='Submit order']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def load(self):
        self.driver.get(self.URL)
        self.wait.until(EC.presence_of_element_located(self.NAME_INPUT))

    def fill_form(self, name: str, email: str):
        name_field = self.wait.until(EC.element_to_be_clickable(self.NAME_INPUT))
        name_field.clear()
        name_field.send_keys(name)

        email_field = self.wait.until(EC.element_to_be_clickable(self.EMAIL_INPUT))
        email_field.clear()
        email_field.send_keys(email)

        submit_btn = self.wait.until(EC.element_to_be_clickable(self.SUBMIT_BTN))
        submit_btn.click()