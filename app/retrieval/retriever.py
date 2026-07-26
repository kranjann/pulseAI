from app.embeddings.embedding_service import EmbeddingService
from app.models.chunk import Chunk
from app.vectordb.vector_store import VectorStore


class Retriever:

    def __init__(
        self,
        embedding_service: EmbeddingService,
        vector_store: VectorStore,
        chunks: list[Chunk],
    ):
        self.embedding_service = embedding_service
        self.vector_store = vector_store
        self.chunks = chunks

    def retrieve(
            self,
            query: str,
            top_k: int = 3,
            threshold: float = 0.5,
        ) -> list[Chunk]:
            ...