import asyncio

from fastmcp import Client, FastMCP

config = {
    "mcpServers": {
        "llm-sandbox": {
            "command": "python3",
            "args": ["-m", "llm_sandbox.mcp_server.server"],
            "env": {
                "BACKEND": "docker",
                # "DOCKER_HOST": "unix:///var/run/docker.sock" // change this to the actual host you are using
            },
        }
    }
}


# In-memory server (ideal for testing)
server = FastMCP("TestServer")
client = Client(server)

# HTTP server
# client = Client("https://example.com/mcp")

# Local Python script
# client = Client("my_mcp_server.py")

# Configuration based.
client = Client(config)


async def main():
    async with client:
        # Basic server interaction
        await client.ping()

        # List available operations
        tools = await client.list_tools()
        resources = await client.list_resources()
        prompts = await client.list_prompts()

        print(tools)
        print(resources)
        print(prompts)

        # Execute operations
        result = await client.call_tool(
            "execute_code", {"code": "print('hello world')", "language": "python"}
        )
        print(result)


asyncio.run(main())
