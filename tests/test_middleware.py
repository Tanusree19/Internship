import asyncio
import logging

from agent_framework import AgentContext, Message
from agents.logging_middleware import LoggingMiddleware


async def main():
    logging.basicConfig(level=logging.INFO)

    middleware = LoggingMiddleware()

    context = AgentContext(
        agent=None,
        messages=[Message(role="user", contents=["Test middleware"])]
    )

    async def successful_call():
        print("Agent execution simulated successfully")

    await middleware.process(context, successful_call)

    print("\nTesting failure handling...")

    async def failing_call():
        raise ValueError("Simulated agent failure")

    try:
        await middleware.process(context, failing_call)
    except ValueError:
        print("Failure handled successfully!")

    print("\nAll middleware tests completed!")


if __name__ == "__main__":
    asyncio.run(main())