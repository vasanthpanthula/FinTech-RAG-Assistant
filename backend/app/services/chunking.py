from langchain_text_splitters import RecursiveCharacterTextSplitter

def create_chunks(documents):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=700,
        chunk_overlap=100,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = []

    for document in documents:
        text_chunks = text_splitter.split_text(document["text"])

        for chunk in text_chunks:
            chunks.append({
                "text": chunk,
                "source": document["source"],
                "page": document["page"]
            })

    return chunks