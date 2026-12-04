from server import mcp
import tools.user_functions  # noqa: F401  (registers the tools)


def main():
    mcp.run()  # stdio transport: Claude Desktop starts this process and talks to it over stdin/stdout


if __name__ == "__main__":
    main()
