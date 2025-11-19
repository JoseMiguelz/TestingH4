import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
from email.mime.text import MIMEText

from utils.config import CORREO_EMISOR, CORREO_PASSWORD, CORREO_RECEPTOR

def enviar_correo(archivo):
    msg = MIMEMultipart()
    msg["From"] = CORREO_EMISOR
    msg["To"] = CORREO_RECEPTOR
    msg["Subject"] = "Reporte de Automatización Selenium"

    msg.attach(MIMEText("Se adjunta reporte generado automáticamente.", "plain"))

    with open(archivo, "rb") as f:
        attach = MIMEApplication(f.read(), _subtype="docx")
        attach.add_header("Content-Disposition", "attachment", filename=archivo)
        msg.attach(attach)

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(CORREO_EMISOR, CORREO_PASSWORD)
    server.send_message(msg)
    server.quit()
