from fastmcp import FastMCP
from main import app

mcp = FastMCP.from_fastapi(app=app)
tools = mcp.get_tools()
print("Registered MCP Tools:")
for tool in tools:
    print(f"- {tool.name}: {tool.description}")