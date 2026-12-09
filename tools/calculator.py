from tools.tool_logger import log_tool_execution


def calculator(a: float, b: float) -> float:
    """Add two numbers and return the result."""

    log_tool_execution("calculator", f"{a} + {b}")

    return a + b