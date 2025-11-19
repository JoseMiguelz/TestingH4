from selenium.webdriver.common.by import By

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.email = (By.ID, "email")
        self.password = (By.ID, "password")
        self.btn_login = (By.CSS_SELECTOR, "button[type='submit']")

    def go_to_login(self, base_url):
        self.driver.get(base_url + "/login")

    def login(self, user, pwd):
        self.driver.find_element(*self.email).send_keys(user)
        self.driver.find_element(*self.password).send_keys(pwd)
        self.driver.find_element(*self.btn_login).click()
