from pypdf import PdfReader

class PersonalKnowledgeBase:
    def __init__(self, pdf_path: str, summary_path: str):
        self.linkedin_text = self._load_pdf(pdf_path)
        self.summary_text = self._load_text(summary_path)

    def _load_pdf(self, path: str) -> str:
        reader = PdfReader(path)
        chunks = []
        for page in reader.pages:
            text = page.extract_text() or ""
            if text.strip():
                chunks.append(text)
        return "\n".join(chunks)

    def _load_text(self, path: str) -> str:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()

    def build_context(self) -> str:
        return f"## Summary\n{self.summary_text}\n\n## LinkedIn Profile\n{self.linkedin_text}\n"

