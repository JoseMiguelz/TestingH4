from docx import Document
from docx.shared import Inches

def generar_docx(titulo, pasos, evidencia, resultado, archivo_salida):
    doc = Document()
    doc.add_heading(titulo, level=1)

    doc.add_heading("Pasos realizados", level=2)
    for p in pasos:
        doc.add_paragraph(f"- {p}")

    doc.add_heading("Resultado", level=2)
    doc.add_paragraph(resultado)

    doc.add_heading("Evidencias", level=2)
    doc.add_picture(evidencia, width=Inches(5))

    doc.save(archivo_salida)
