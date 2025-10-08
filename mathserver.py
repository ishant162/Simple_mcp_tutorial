from mcp.server.fastmcp import FastMCP

# Basic server name
mcp = FastMCP('Math')


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a+b


@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply the given numbers"""
    return a*b


# The transport='stdio' tells the server to:
# Use Std ip/op to receive and respond to tool function calls
if __name__ == "__main__":
    mcp.run(transport='stdio')
