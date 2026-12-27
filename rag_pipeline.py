import os

from dotenv import load_dotenv
from openai import OpenAI

from document_loader import load_documents
from chunking import create_chunks
from embeddings import EmbeddingGenerator
from vector_store import VectorStore


load_dotenv()


class RAGPipeline:

    def __init__(self):

        api_key = os.getenv("OPENAI_API_KEY")

        if not api_key:
            raise ValueError(
                "OpenAI API key not found in .env"
            )

        self.client = OpenAI(api_key=api_key)

        self.embedding_generator = EmbeddingGenerator(
            self.client
        )

        self.vector_store = VectorStore()

        self.chat_model = os.getenv(
            "OPENAI_CHAT_MODEL",
            "gpt-4o-mini"
        )

        self.is_ready = False

    def build_knowledge_base(self):

        print("Building maintenance knowledge base...")

        documents = load_documents()

        if not documents:
            raise ValueError(
                "No maintenance documents found in documents folder."
            )

        chunks = create_chunks(documents)

        if not chunks:
            raise ValueError("No text chunks created.")

        texts = [
            chunk["text"]
            for chunk in chunks
        ]

        embeddings = self.embedding_generator.generate_embeddings(
            texts
        )

        self.vector_store.add_embeddings(
            embeddings,
            chunks
        )

        self.is_ready = True

        print("Knowledge base created successfully.")
        print(f"Total chunks: {len(chunks)}")

    def ask_question(self, question):

        if not self.is_ready:
            raise RuntimeError("Knowledge base is not ready.")

        query_embedding = (
            self.embedding_generator.generate_query_embedding(
                question
            )
        )

        retrieved_chunks = self.vector_store.search(
            query_embedding,
            top_k=3
        )

        if not retrieved_chunks:
            return {
                "answer": "No relevant maintenance information was found.",
                "category": "Unknown",
                "priority": "Unknown",
                "chunks": []
            }

        # Reject weakly related results.
        if retrieved_chunks[0]["score"] < 0.30:
            return {
                "answer": (
                    "The available maintenance documents do not "
                    "contain enough information to answer this question."
                ),
                "category": "Unknown",
                "priority": "Unknown",
                "chunks": retrieved_chunks
            }

        context = "\n\n".join(
            [
                f"Source: {chunk['source']}\n"
                f"Content: {chunk['text']}"
                for chunk in retrieved_chunks
            ]
        )

        prompt = f"""
You are an industrial maintenance assistant.

Answer the user's question using ONLY the context below.

Rules:
1. Do not use outside knowledge.
2. Do not invent facts.
3. If the answer is not available in the context,
   clearly say that the documents do not contain enough information.
4. Explain the answer in simple English.
5. Give practical recommendations only if they are supported by context.

Maintenance Context:

{context}

User Question:

{question}

Provide your response in this format:

Category:
Priority:
Explanation:
Recommended Action:
"""

        response = self.client.chat.completions.create(
            model=self.chat_model,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a document-grounded maintenance assistant. "
                        "Never answer using information outside the supplied context."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0
        )

        answer = response.choices[0].message.content

        return {
            "answer": answer,
            "category": "Maintenance",
            "priority": "See generated response",
            "chunks": retrieved_chunks
        }