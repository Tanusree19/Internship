
import asyncio
from dotenv import load_dotenv
from agent_framework.openai import OpenAIChatCompletionClient

load_dotenv()

async def main():
    client = OpenAIChatCompletionClient()

    response = await client.get_response(
        "Explain what an AI agent is in two simple sentences."
    )

    print("\nLLM Response:")
    print(response.text)

    await client.close()

if __name__ == "__main__":
    asyncio.run(main())
