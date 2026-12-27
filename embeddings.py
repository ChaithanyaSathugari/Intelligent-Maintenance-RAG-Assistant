from openai import OpenAI
import os


class EmbeddingGenerator:

    def __init__(self, client):

        self.client = client

        self.model = os.getenv(
            "OPENAI_EMBEDDING_MODEL",
            "text-embedding-3-small"
        )

    def generate_embeddings(self, texts):

        response = self.client.embeddings.create(
            model=self.model,
            input=texts
        )

        return [
            item.embedding
            for item in response.data
        ]

    def generate_query_embedding(self, text):

        response = self.client.embeddings.create(
            model=self.model,
            input=[text]
        )

        return response.data[0].embedding