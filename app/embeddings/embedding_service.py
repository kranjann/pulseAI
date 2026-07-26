from sentence_transformers import SentenceTransformer

from app.embeddings.exceptions import EmbeddingError
from app.models.chunk import Chunk


class EmbeddingService:
    """
    Converts chunk text into semantic embeddings.
    """

    def __init__(self, model_name: str):
        self.model = SentenceTransformer(model_name)

    def embed_chunks(self, chunks: list[Chunk]) -> list[Chunk]:

        if not chunks:
            return  []
        
        try:
            texts = [chunk.text for chunk in chunks]

            embeddings = self.model.encode(texts)

            for chunk, embedding in zip(chunks, embeddings):
                chunk.embedding = embedding.tolist()

            return chunks

        except Exception as exc:
            raise EmbeddingError(
                "Failed to generate embeddings."
            ) from exc
    
    def embed_query(self, query: str) -> list[float]:
        """
        Generates an embedding for a user query.
        """
        return self.model.encode(query).tolist()
    
        if not query.strip():
            return []
        
        query_embedding = self.embedding_service.embed_query(query)

        indices, scores = self.vector_store.search(
            query_embedding=query_embedding,
            top_k=top_k,
        )

        results = []

        for index, score in zip(indices, scores):

            if score < threshold:
                continue

            results.append(self.chunks[index])

        return results