from fastmcp import FastMCP

mcp = FastMCP("Math Server")

@mcp.tool()
def multiply_numbers(a: int, b: int) -> int:
    """Multiply two numbers"""
    return a * b

@mcp.tool()
def shout_text(text: str) -> str:
    """Convert text to uppercase and add exclamation marks"""
    return text.upper() + "!!!"

# Expose the internal ASGI app for Uvicorn
app = mcp._http_app if hasattr(mcp, '_http_app') else mcp.http_app