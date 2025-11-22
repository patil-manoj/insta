import PyPDF2
import re

class PDFExtractor:
    def __init__(self, pdf_path):
        self.pdf_path = pdf_path
        self.text = ""

    def extract_text(self):
        """Extracts text from the PDF file."""
        try:
            with open(self.pdf_path, 'rb') as file:
                reader = PyPDF2.PdfReader(file)
                text = ""
                for page in reader.pages:
                    text += page.extract_text() + "\n"
                self.text = self._clean_text(text)
                return self.text
        except Exception as e:
            print(f"Error extracting text from PDF: {e}")
            return ""

    def _clean_text(self, text):
        """Basic text cleaning."""
        # Remove excessive whitespace
        text = re.sub(r'\s+', ' ', text)
        return text.strip()

    def get_chunks(self, chunk_size=3000):
        """Splits text into chunks for the LLM."""
        if not self.text:
            self.extract_text()
        
        chunks = []
        for i in range(0, len(self.text), chunk_size):
            chunks.append(self.text[i:i+chunk_size])
        return chunks

if __name__ == "__main__":
    # Test
    import sys
    if len(sys.argv) > 1:
        extractor = PDFExtractor(sys.argv[1])
        print(f"Extracted {len(extractor.extract_text())} characters.")
