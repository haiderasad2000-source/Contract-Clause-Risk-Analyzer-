from typing import Optional
import io
from PyPDF2 import PdfReader
from docx import Document as DocxDocument

class TextExtractor:
    @staticmethod
    def extract_from_pdf(content: bytes) -> Optional[str]:
        try:
            reader = PdfReader(io.BytesIO(content))
            text = ""
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
            return text if text.strip() else None
        except Exception as e:
            print(f"PDF extraction error: {e}")
            return None

    @staticmethod
    def extract_from_docx(content: bytes) -> Optional[str]:
        try:
            doc = DocxDocument(io.BytesIO(content))
            text = "\n".join([para.text for para in doc.paragraphs])
            return text if text.strip() else None
        except Exception as e:
            print(f"DOCX extraction error: {e}")
            return None

    @staticmethod
    def extract_from_file(content: bytes, filename: str) -> Optional[str]:
        if filename.lower().endswith('.pdf'):
            return TextExtractor.extract_from_pdf(content)
        elif filename.lower().endswith('.docx') or filename.lower().endswith('.doc'):
            return TextExtractor.extract_from_docx(content)
        elif filename.lower().endswith('.txt'):
            try:
                return content.decode('utf-8')
            except:
                return None
        else:
            return None
