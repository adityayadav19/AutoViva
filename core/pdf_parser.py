from pypdf import PdfReader
from io import BytesIO

def parse_pdf(file_bytes: bytes):
    reader = PdfReader(BytesIO(file_bytes))
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text
