from abc import ABC, abstractmethod
from ollama import AsyncClient


class LLMProvider(ABC):

    @abstractmethod
    async def generate(
        self,
        prompt: str,
        schema: dict
    ) -> str:
        """
        Generate structured response.
        """
        pass


class OllamaProvider(LLMProvider):

    def __init__(
        self,
        model: str = "llama3.2",
        host: str = "http://localhost:11434"
    ):
        self.client = AsyncClient(host=host)
        self.model = model

    async def generate(
        self,
        prompt: str,
        schema: dict
    ) -> str:

        response = await self.client.chat(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": """
Return ONLY valid JSON.
Do not return markdown.
Do not return explanations.
"""
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            format=schema
        )

        return response["message"]["content"]