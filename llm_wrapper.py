import asyncio
from typing import Generic, Type, TypeVar

from pydantic import BaseModel, ValidationError

from llm_provider import LLMProvider

T = TypeVar("T", bound=BaseModel)


class StructuredLLM(Generic[T]):

    def __init__(
        self,
        provider: LLMProvider,
        max_retries: int = 3,
        timeout_seconds: int = 30
    ):
        self.provider = provider
        self.max_retries = max_retries
        self.timeout_seconds = timeout_seconds

    async def generate(
        self,
        prompt: str,
        response_model: Type[T]
    ) -> T:

        schema = response_model.model_json_schema()

        current_prompt = prompt

        for attempt in range(
            1,
            self.max_retries + 1
        ):
            try:

                response = await asyncio.wait_for(
                    self.provider.generate(
                        current_prompt,
                        schema
                    ),
                    timeout=self.timeout_seconds
                )

                validated = (
                    response_model
                    .model_validate_json(response)
                )

                return validated

            except ValidationError as ex:

                if attempt == self.max_retries:
                    raise

                current_prompt = f"""
The previous response failed validation.

Validation Error:
{str(ex)}

Original Request:
{prompt}

Return valid JSON matching the schema.
"""

            except Exception:

                if attempt == self.max_retries:
                    raise

        raise RuntimeError(
            "Unable to generate valid response"
        )