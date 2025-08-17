from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Math")


@mcp.tool()
def add(a:int, b:int) -> int:
    """add a and b

    Args:
        a (int): first int
        b (int): second int

    """
    return a + b

@mcp.tool()
def multiply(a:int, b:int) -> int:
    """Multiply a and b

    Args:
        a (int): first int
        b (int): second int

    """
    return a * b

# run the server
if __name__ == "__main__":
    mcp.run(transport="stdio")



