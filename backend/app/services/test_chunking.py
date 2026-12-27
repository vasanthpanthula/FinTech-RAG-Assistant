from backend.app.services.ingestion import extract_text_from_pdfs
from backend.app.services.chunking import create_chunks

def main():
    print("Reading PDF documents...")

    documents = extract_text_from_pdfs()

    print("Total pages:", len(documents))

    print("\nCreating text chunks...")

    chunks = create_chunks(documents)

    print("Total chunks created:", len(chunks))

    print("\nFirst 3 chunks:\n")

    for index, chunk in enumerate(chunks[:3], start=1):
        print(f"Chunk {index}")
        print("Source:", chunk["source"])
        print("Page:", chunk["page"])
        print("Text:", chunk["text"][:250])
        print("-" * 50)

if __name__ == "__main__":
    main()
    