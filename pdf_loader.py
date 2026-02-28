from pypdf import PdfReader
pdf_path = 'E:/AI_ML_Tasks/Task3/Content/Introduction-to-Simulation.pdf'
def load_pdf_text(pdf_path):
    reader = PdfReader(pdf_path)
    text = ""

    for page in reader.pages:
        text += page.extract_text() + "\n"

    return text