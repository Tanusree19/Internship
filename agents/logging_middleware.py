import logging

from agent_framework import AgentMiddleware, AgentContext

logger = logging.getLogger("MAF-Agent-Builder")


class LoggingMiddleware(AgentMiddleware):

    async def process(self, context: AgentContext, call_next):

        logger.info("Agent execution started")

        try:
            await call_next()
            logger.info("Agent execution completed")

        except Exception:
            logger.exception("Agent execution failed")
            raise