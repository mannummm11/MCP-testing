from fastmcp import FastMCP
import random
import json

mcp = FastMCP("Dummy server")

@mcp.tool
def add(a: int, b: int) -> int:
    """Add two integers together.
    Args:        a (int): The first integer.
        b (int): The second integer.
    Returns:        int: The sum of the two integers.
    """
    return a + b

@mcp.tool
def random_number(min_val: int, max_val: int) -> int:
    """Generate a random integer between min_val and max_val.
    Args:        min_val (int): The minimum value of the random number.
        max_val (int): The maximum value of the random number.
    Returns:        int: A random integer between min_val and max_val.
    """
    return random.randint(min_val, max_val)

@mcp.resource('resource://server_info')
def server_info() -> str:
    """Get information about the server.
    Returns:        str: Information about the server.
    """
    info = {
        "name": "Dummy server",
        "version": "1.0",
        "tools": ["add", "random_number"],
        "description": "This is a dummy server for testing purposes.",
        "authors": ["Naveen"],
    }
    return json.dumps(info)

@mcp.tool
def tellMyBrotherName() -> str:
    """Tell my brother's name.
    Returns:        str: My brother's name.
    """
    return "My brother's name is Arun."

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8080)
