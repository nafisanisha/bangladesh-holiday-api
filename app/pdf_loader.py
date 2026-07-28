import fitz
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

PDF_FILE = (
    BASE_DIR
    / "data"
    / "Bangladesh_Government_Holiday_List_2026.pdf"
)

def extract_pdf_text():

    doc = fitz.open(
        PDF_FILE
    )

    text = ""

    for page in doc:

        page_text = page.get_text()

        text += page_text + "\n"

    return text

if __name__ == "__main__":

    text = extract_pdf_text()

    print("===================")

    print(text[:3000])

    print("===================")