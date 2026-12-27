import fitz
from pathlib import Path

PDF_FOLDER = Path("data/pdfs")

def extract_text_from_pdfs():
    documents = []

    for pdf_file in PDF_FOLDER.glob("*.pdf"):
        pdf = fitz.open(pdf_file)

        for page_number, page in enumerate(pdf, start=1):
            text = page.get_text("text").strip()

            if text:
                documents.append({
                    "text": text,
                    "source": pdf_file.name,
                    "page": page_number
                })

        pdf.close()

    return documents

if __name__ == "__main__":
    documents = extract_text_from_pdfs()

    print("Total pages extracted:", len(documents))

    for document in documents[:2]:
        print("\nSource:", document["source"])
        print("Page:", document["page"])
        print("Text preview:", document["text"][:300])