import asyncio

from llm_models import Employee
from llm_provider import OllamaProvider
from llm_wrapper import StructuredLLM


async def main():

    provider = OllamaProvider(
        model="llama3.2"
    )

    llm = StructuredLLM(
        provider=provider,
        max_retries=3,
        timeout_seconds=60
    )

    employee = await llm.generate(
        prompt="""
Generate a profile for a senior .NET Technical Lead.

Requirements:
- Azure
- Microservices
- SQL Server
- REST API
- Docker

Return realistic data.
""",
        response_model=Employee
    )

    print("\nGenerated Object:")
    print(employee)

    print("\nAs Dictionary:")
    print(employee.model_dump())


if __name__ == "__main__":
    asyncio.run(main())