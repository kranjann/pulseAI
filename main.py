from pathlib import Path

from dotenv import load_dotenv

from app.chunking.chunking_service import ChunkingService
from app.embeddings.embedding_service import EmbeddingService
from app.llm.llm_service import LLMService
from app.loaders.incident_loader import IncidentLoader
from app.prompts.context_builder import ContextBuilder
from app.prompts.prompt_builder import PromptBuilder
from app.retrieval.retriever import Retriever
from app.vectordb.vector_store import VectorStore

load_dotenv()


def main():

    # ------------------------------------------------------------------
    # Load knowledge base
    # ------------------------------------------------------------------

    loader = IncidentLoader()
    incidents = loader.load(Path("app/knowledge_base/incidents.json"))

    print(f"Loaded {len(incidents)} incidents")

    # ------------------------------------------------------------------
    # Chunk incidents
    # ------------------------------------------------------------------

    chunking_service = ChunkingService()
    chunks = chunking_service.create_chunks(incidents)

    print(f"Created {len(chunks)} chunks")

    # ------------------------------------------------------------------
    # Generate embeddings
    # ------------------------------------------------------------------

    embedding_service = EmbeddingService("all-MiniLM-L6-v2")
    embedding_service.embed_chunks(chunks)

    # ------------------------------------------------------------------
    # Build vector database
    # ------------------------------------------------------------------

    vector_store = VectorStore()
    vector_store.build(chunks)

    # ------------------------------------------------------------------
    # Create retriever
    # ------------------------------------------------------------------

    retriever = Retriever(
        embedding_service,
        vector_store,
        chunks,
    )

    # ------------------------------------------------------------------
    # Simulated current pipeline failure
    # (Later this will come from LogParser)
    # ------------------------------------------------------------------

    current_failure = """
Test Name:
test_valid_login

Component:
Authentication

Assertion:
assert response.status_code == 200

Failure Summary:
Received HTTP 401 Unauthorized during login.
"""

    # ------------------------------------------------------------------
    # Retrieve similar historical incidents
    # ------------------------------------------------------------------

    retrieved_chunks = retriever.retrieve(
        query=current_failure,
        top_k=3,
    )

    # ------------------------------------------------------------------
    # Build historical context
    # ------------------------------------------------------------------

    context_builder = ContextBuilder()

    historical_context = context_builder.build(
        retrieved_chunks
    )

    # ------------------------------------------------------------------
    # Build prompt
    # ------------------------------------------------------------------

    prompt_builder = PromptBuilder()

    prompt = prompt_builder.build_pipeline_failure_prompt(
        current_failure=current_failure,
        historical_context=historical_context,
    )

    # ------------------------------------------------------------------
    # Generate AI analysis
    # ------------------------------------------------------------------

    llm_service = LLMService()

    analysis = llm_service.generate(prompt)

    # ------------------------------------------------------------------
    # Print result
    # ------------------------------------------------------------------

    print("\n" + "=" * 80)
    print("AI PIPELINE FAILURE ANALYSIS")
    print("=" * 80)
    print(analysis)


if __name__ == "__main__":
    main()