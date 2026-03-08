
from fastmcp import FastMCP

mcp = FastMCP("Math")

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers"""
    return a * b

if __name__ == "__main__":
    # Usar SSE en lugar de stdio para mejor compatibilidad con Windows
    import uvicorn
    uvicorn.run(mcp.get_asgi_app(), host="127.0.0.1", port=8765)
