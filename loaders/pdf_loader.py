from pypdf import PdfReader

class PdfLoader:
    def load(self, path):
        reader = PdfReader(path)

        text = ""

        for page in reader.pages:
            text += page.extract_text() + "\n"

        return text