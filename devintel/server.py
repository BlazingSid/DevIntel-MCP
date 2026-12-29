from mcp.server import MCPServer
from devintel.git_tools import get_repo_status as repo_status
from devintel.git_tools import get_commit_history as commit_history
from devintel.git_tools import list_branches, get_diff_summary
from devintel.github_tools import get_github_repo, get_github_commits

mcp = MCPServer("DevIntel MCP")


@mcp.tool()
def get_repo_status(repo_path: str) -> str:
    """Inspect the working tree status of a Git repository"""
    return repo_status(repo_path)

@mcp.tool()
def get_commit_history(
    repo_path: str,
    limit: int = 10
) -> list[dict[str, str]]:
    """Retrieve recent commits from a local Git repository."""
    return commit_history(repo_path, limit)

mcp.add_tool(list_branches)
mcp.add_tool(get_diff_summary)
mcp.add_tool(get_github_repo)
mcp.add_tool(get_github_commits)


if __name__ == "__main__":
    mcp.run(transport="stdio")