from PyPDF2 import PdfReader


def extract_pdf_text(pdf):

    text = ""

    pdf_reader = PdfReader(pdf)

    for page in pdf_reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text

    return text