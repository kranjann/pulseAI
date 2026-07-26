from openai import OpenAI

from app.llm.exceptions import LLMError


class LLMService:
    """
    Responsible for communicating with the OpenAI API.
    """

    def __init__(self):
        self.client = OpenAI()

    def generate(self, prompt: str) -> str:
        """
        Sends a prompt to the LLM and returns the generated response.
        """

        try:
            response = self.client.responses.create(
                model="gpt-4.1-mini",
                input=prompt,
            )

            return response.output_text

        except Exception as exc:
            raise LLMError(
                "Failed to generate LLM response."
            ) from exc