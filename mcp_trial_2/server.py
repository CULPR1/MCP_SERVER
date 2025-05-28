import sys
from pathlib import Path

# Add the package's parent directory to PYTHONPATH
mcp_path = Path("path/to/mcp-1.9.1").resolve()  # Adjust path
sys.path.append(str(mcp_path.parent))

from mcp.server.fastmcp import FastMCP
# Create an MCP server
mcp = FastMCP("Demo")
