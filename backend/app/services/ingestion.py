
import fitz
from pathlib import Path

# Get the project root directory
BASE_DIR = Path(__file__).resolve().parents[3]

# PDF folder location
PDF_FOLDER = BASE_DIR / "data" / "pdfs"


def extract_text_from_pdfs():
    documents = []

    if not PDF_FOLDER.exists():
        raise FileNotFoundError(
            f"PDF folder not found: {PDF_FOLDER}"
        )

    pdf_files = list(PDF_FOLDER.glob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError(
            f"No PDF files found in: {PDF_FOLDER}"
        )

    for pdf_file in pdf_files:
        pdf = fitz.open(pdf_file)

        try:
            for page_number, page in enumerate(pdf, start=1):
                text = page.get_text("text").strip()

                if text:
                    documents.append({
                        "text": text,
                        "source": pdf_file.name,
                        "page": page_number
                    })
        finally:
            pdf.close()

    return documents


if __name__ == "__main__":
    documents = extract_text_from_pdfs()

    print("Total pages extracted:", len(documents))

    for document in documents[:2]:
        print("\nSource:", document["source"])
        print("Page:", document["page"])
        print("Text preview:", document["text"][:300])
