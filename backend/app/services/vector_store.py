
from pathlib import Path
import chromadb

from chromadb.utils.embedding_functions import DefaultEmbeddingFunction

from backend.app.services.ingestion import extract_text_from_pdfs
from backend.app.services.chunking import create_chunks

BASE_DIR = Path(__file__).resolve().parents[3]
DB_PATH = BASE_DIR / "vector_db"

COLLECTION_NAME = "fintech_knowledge"

def create_vector_database():

    print("Loading lightweight ONNX embedding model...")

    embedding_function = DefaultEmbeddingFunction()

    print("Reading PDF documents...")
    documents = extract_text_from_pdfs()

    print("Creating chunks...")
    chunks = create_chunks(documents)

    if not chunks:
        raise ValueError("No PDF chunks found. Check data/pdfs folder.")

    print("Total chunks:", len(chunks))

    client = chromadb.PersistentClient(path=str(DB_PATH))

    # Create or reuse the collection
    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=embedding_function,
        metadata={"hnsw:space": "cosine"}
    )

    print("Generating embeddings and storing chunks...")

    batch_size = 50

    for start in range(0, len(chunks), batch_size):

        batch = chunks[start:start + batch_size]

        texts = [chunk["text"] for chunk in batch]

        ids = [
            f"chunk-{i}"
            for i in range(start, start + len(batch))
        ]

        metadatas = [
            {
                "source": chunk["source"],
                "page": chunk["page"]
            }
            for chunk in batch
        ]

        # ChromaDB generates embeddings automatically
        collection.upsert(
            ids=ids,
            documents=texts,
            metadatas=metadatas
        )

        print(
            f"Stored {start + len(batch)} / {len(chunks)} chunks"
        )

    print("\nVector database created successfully!")
    print("Total stored chunks:", collection.count())

if __name__ == "__main__":
    create_vector_database()