import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.login_page import LoginPage

import time
from selenium import webdriver
from pages.login_page import LoginPage
from utils.config import BASE_URL, USER_EMAIL, USER_PASSWORD
from utils.doc_generator import generar_docx

def test_login():
    driver = webdriver.Chrome()

    login = LoginPage(driver)
    login.go_to_login(BASE_URL)
    login.login(USER_EMAIL, USER_PASSWORD)

    time.sleep(2)

    screenshot = "reports/login_result.png"
    driver.save_screenshot(screenshot)

    generar_docx(
        titulo="Test Login - Laravel",
        pasos=[
            "Abrir URL del login",
            "Ingresar correo",
            "Ingresar contraseña",
            "Click en Iniciar Sesión"
        ],
        evidencia=screenshot,
        resultado="OK - Login procesado",
        archivo_salida="reports/reporte_login.docx"
    )

    driver.quit()
