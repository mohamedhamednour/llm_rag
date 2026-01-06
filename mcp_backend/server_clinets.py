from langchain_mcp_adapters.client import MultiServerMCPClient
import sys


mcp_client = MultiServerMCPClient({
            "product_service": {
                "command": sys.executable,
                "args": ["-m", "mcp_backend.mcp_server_products"],
                "transport": "stdio"
            },
        })