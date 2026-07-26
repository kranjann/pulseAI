from pathlib import Path

from app.chunking.chunking_service import ChunkingService
from app.embeddings.embedding_service import EmbeddingService
from app.loaders.incident_loader import IncidentLoader
from app.vectordb.vector_store import VectorStore
from app.prompts.context_builder import ContextBuilder


def main():
    # Load incidents
    loader = IncidentLoader()
    incidents = loader.load(Path("app/knowledge_base/incidents.json"))
    print(f"Loaded {len(incidents)} incidents")

    # Create chunks
    chunking_service = ChunkingService()
    chunks = chunking_service.create_chunks(incidents)
    print(f"Created {len(chunks)} chunks")

    # Generate embeddings
    embedding_service = EmbeddingService("all-MiniLM-L6-v2")
    embedded_chunks = embedding_service.embed_chunks(chunks)
    print("Generated embeddings")

    # Build FAISS index
    vector_store = VectorStore()
    vector_store.build(embedded_chunks)
    print("Built FAISS vector index")

    # ----------------------------------------------------
    # Test Search
    # ----------------------------------------------------
    query = "JWT token expired during login"

    print("\nSearching for:")
    print(f'"{query}"\n')

    query_embedding = embedding_service.embed_query(query)

    indices, scores = vector_store.search(
        query_embedding=query_embedding,
        top_k=3,
    )

    print("Top 3 Results")
    print("-" * 80)

    for rank, (index, score) in enumerate(zip(indices, scores), start=1):
        chunk = embedded_chunks[index]

        print(f"Rank       : {rank}")
        print(f"Similarity : {score:.4f}")
        print(f"Chunk ID   : {chunk.chunk_id}")
        print(f"Incident ID: {chunk.incident_id}")
        print(f"Title      : {chunk.text.splitlines()[1]}")
        print("-" * 80)
    
    context_builder = ContextBuilder()

    context = context_builder.build(results)

    print("\nGenerated Context")
    print("=" * 80)
    print(context)


if __name__ == "__main__":
    main()