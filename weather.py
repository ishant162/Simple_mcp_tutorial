from mcp.server.fastmcp import FastMCP

# Basic server name
mcp = FastMCP('Weather')


@mcp.tool()
async def get_weather(localtion: str) -> str:
    """Get the weather location"""
    return "It's always raining in Seattle"


if __name__ == "__main__":
    mcp.run(transport='streamable-http')
