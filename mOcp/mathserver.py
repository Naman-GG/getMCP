from mcp.server.fastmcp import FastMCP
mcp = FastMCP("Math")

@mcp.tool()
def add(a:int, b:int)->int:
    """Adds two numbers together"""
    return a + b

@mcp.tool()
def sub(a:int, b:int)->int:
    """Subtracts one number from another"""
    return a - b

@mcp.tool()
def multiple(a:int, b:int)->int:
    """Multiplies two numbers together"""
    return a * b

if __name__ == "__main__":
    mcp.run(transport = "stdio")
#