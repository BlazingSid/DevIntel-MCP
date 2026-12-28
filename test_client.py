import asyncio
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters


async def main():
    server = StdioServerParameters(
        command=sys.executable,
        args=["-m", "devintel.server"]
    )

    async with Client(server) as client:
        # Discover available tools
        response = await client.list_tools()

        print("Available tools:")
        for tool in response.tools:
            print(tool.name)
            print(tool.description)
            print(tool.input_schema)

        # Invoke the tool
        result = await client.call_tool(
            "get_repo_status",
            {
                "repo_path": str(Path.cwd())
            }
        )

        print("\nTool response:")
        print(result.structured_content)
        print(result.content)


if __name__ == "__main__":
    asyncio.run(main())