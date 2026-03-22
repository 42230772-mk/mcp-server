from mcp.server.fastmcp import FastMCP

mcp = FastMCP("my-first-mcp-server")


# Tool 1: Calculator
@mcp.tool()
def calculator(expression: str) -> str:
    """
    Evaluate a simple math expression like '2 + 2' or '10 * 5'
    """
    try:
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"Error: {str(e)}"


@mcp.tool()
def echo(text: str) -> str:
    """
    Echo back the input text
    """
    return text


@mcp.tool()
def weather(city: str) -> str:
    """
    Return a simple weather message for a city
    """
    return f"Weather for {city}: sunny, 25C"


# Run the server
if __name__ == "__main__":
    mcp.run()
