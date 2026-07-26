import faiss
import numpy as np

from app.models.chunk import Chunk
from app.vectordb.exception import VectorStoreError


class VectorStore:
    """
    Stores embeddings in a FAISS index and performs similarity search.
    """

    def __init__(self):
        self.index = None

    def build(self, chunks: list[Chunk]) -> None:
        """
        Builds a FAISS index from chunk embeddings.
        """

        if not chunks:
            return

        if any(chunk.embedding is None for chunk in chunks):
            raise VectorStoreError(
                "All chunks must have embeddings before building the vector index."
            )

        embeddings = [chunk.embedding for chunk in chunks]

        embeddings = np.array(embeddings, dtype=np.float32)

        # Normalize so Inner Product == Cosine Similarity
        faiss.normalize_L2(embeddings)

        dimension = embeddings.shape[1]

        self.index = faiss.IndexFlatIP(dimension)

        self.index.add(embeddings)

    def search(
        self,
        query_embedding: list[float],
        top_k: int,
    ) -> tuple[list[int], list[float]]:
        """
        Searches the FAISS index and returns the indices and
        cosine similarity scores of the Top-K nearest neighbors.
        """

        if self.index is None:
            raise VectorStoreError(
                "Vector index has not been built."
            )

        query_embedding = np.array(
            [query_embedding],
            dtype=np.float32,
        )

        faiss.normalize_L2(query_embedding)

        scores, indices = self.index.search(
            query_embedding,
            top_k,
        )

        return indices[0].tolist(), scores[0].tolist()