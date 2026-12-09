import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger("MAF-Agent-Builder")


def log_tool_execution(tool_name, query):
    logger.info(
        "Tool executed: %s | Input: %s",
        tool_name,
        query
    ) 