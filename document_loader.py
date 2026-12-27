from pathlib import Path
from pypdf import PdfReader


BASE_DIR = Path(__file__).resolve().parent
DOCUMENTS_DIR = BASE_DIR / "documents"


def load_documents():

    documents = []

    DOCUMENTS_DIR.mkdir(exist_ok=True)

    for file_path in DOCUMENTS_DIR.iterdir():

        if file_path.suffix.lower() == ".txt":

            text = file_path.read_text(
                encoding="utf-8",
                errors="ignore"
            )

            if text.strip():
                documents.append({
                    "text": text,
                    "source": file_path.name
                })

        elif file_path.suffix.lower() == ".pdf":

            reader = PdfReader(str(file_path))

            for page_number, page in enumerate(reader.pages, start=1):

                text = page.extract_text() or ""

                if text.strip():
                    documents.append({
                        "text": text,
                        "source": file_path.name,
                        "page": page_number
                    })

    return documents