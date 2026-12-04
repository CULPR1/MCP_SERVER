from server import mcp
import tools.seller_functions  # noqa: F401  (registers the tools)


def main():
    mcp.run()  # stdio transport; never print() to stdout here, it would corrupt the MCP messages


if __name__ == "__main__":
    main()
