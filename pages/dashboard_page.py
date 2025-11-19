from selenium.webdriver.common.by import By

class DashboardPage:
    def __init__(self, driver):
        self.driver = driver
        self.selector_usuario = (By.CSS_SELECTOR, "div.user-info")  # EDITAR

    def validar_ingreso(self):
        return self.driver.find_element(*self.selector_usuario).is_displayed()
