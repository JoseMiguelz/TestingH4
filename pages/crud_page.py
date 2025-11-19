from selenium.webdriver.common.by import By

class CrudPage:
    def __init__(self, driver):
        self.driver = driver
        self.btn_crear = (By.ID, "btnCreate")
        self.nombre = (By.ID, "name")
        self.descripcion = (By.ID, "description")
        self.btn_guardar = (By.CSS_SELECTOR, "button[type='submit']")
        self.btn_editar = (By.CSS_SELECTOR, ".btn-edit")
        self.btn_actualizar = (By.ID, "btnUpdate")

    def crear_registro(self, nombre, descripcion):
        self.driver.find_element(*self.btn_crear).click()
        self.driver.find_element(*self.nombre).send_keys(nombre)
        self.driver.find_element(*self.descripcion).send_keys(descripcion)
        self.driver.find_element(*self.btn_guardar).click()

    def editar_registro(self, nombreNuevo):
        self.driver.find_element(*self.btn_editar).click()
        campo = self.driver.find_element(*self.nombre)
        campo.clear()
        campo.send_keys(nombreNuevo)
        self.driver.find_element(*self.btn_actualizar).click()
