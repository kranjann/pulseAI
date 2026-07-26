from app.models.chunk import Chunk


class ContextBuilder:
    """
    Builds the retrieval context that will be sent to the LLM.
    """

    def build(self, chunks: list[Chunk]) -> str:
        """
        Converts retrieved chunks into a formatted context string.
        """

        if not chunks:
            return "No similar historical incidents were found."

        sections = []

        for index, chunk in enumerate(chunks, start=1):
            sections.append(
                f"""
Incident #{index}
{'=' * 60}

{chunk.text}
""".strip()
            )

        return "\n\n".join(sections)