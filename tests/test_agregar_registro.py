import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.login_page import LoginPage

import time
from selenium import webdriver
from pages.login_page import LoginPage
from pages.crud_page import CrudPage
from utils.config import BASE_URL, USER_EMAIL, USER_PASSWORD
from utils.doc_generator import generar_docx

def test_crear_registro():
    driver = webdriver.Chrome()
    login = LoginPage(driver)
    crud = CrudPage(driver)

    login.go_to_login(BASE_URL)
    login.login(USER_EMAIL, USER_PASSWORD)
    time.sleep(2)

    crud.crear_registro("Juan Pérez", "Alumno nuevo")
    time.sleep(2)

    screenshot = "reports/crear.png"
    driver.save_screenshot(screenshot)

    generar_docx(
        titulo="Test: Crear Registro",
        pasos=["Login", "Ir a módulo", "Crear nuevo registro", "Guardar"],
        evidencia=screenshot,
        resultado="TEST OK",
        archivo_salida="reports/reporte_crear.docx"
    )

    driver.quit()
