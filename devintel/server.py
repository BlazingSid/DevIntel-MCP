from mcp.server import MCPServer
from devintel.git_tools import get_repo_status as repo_status

mcp = MCPServer("DevIntel MCP")


@mcp.tool()
def get_repo_status(repo_path: str) -> str:
    """Inspect the working tree status of a Git repository"""
    return repo_status(repo_path)


if __name__ == "__main__":
    mcp.run(transport="stdio")