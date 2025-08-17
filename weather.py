from mcp.server.fastmcp import FastMCP


mcp = FastMCP("Weather")

@mcp.tool()
async def get_weather(location : str) -> str:
    """Get the Weather Location

    Args:
        location (str): _description_
    """
    return "It's always raining in California"


if __name__ == "__main__":
    mcp.run(transport="streamable-http")

