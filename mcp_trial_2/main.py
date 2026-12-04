from server import mcp
import tools.calculate  # noqa: F401  (registers the tool)


def main():
    mcp.run()  # stdio transport; don't print() to stdout, it would corrupt the MCP messages


if __name__ == "__main__":
    main()
