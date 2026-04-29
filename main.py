from mcp.server.fastmcp import FastMCP

mcp = FastMCP("TikTok MCP Server")

@mcp.tool()
def hello(name: str) -> str:
    return f"Hello {name}, your MCP server is working."

app = mcp.streamable_http_app()
