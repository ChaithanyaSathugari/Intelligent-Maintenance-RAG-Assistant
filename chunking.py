def create_chunks(documents, chunk_size=500, overlap=100):

    chunks = []

    for document in documents:

        text = document["text"]

        start = 0

        while start < len(text):

            end = start + chunk_size

            chunk_text = text[start:end].strip()

            if chunk_text:

                chunks.append({
                    "text": chunk_text,
                    "source": document["source"],
                    "page": document.get("page")
                })

            if end >= len(text):
                break

            start = end - overlap

    return chunks