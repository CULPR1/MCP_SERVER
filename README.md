# MCP projects

My work with the Model Context Protocol (MCP) during my internship at Acxhange India
(May–June 2025): building tools that Claude Desktop can call, from a first demo
server to a full store with no frontend.

| Folder | What it is |
|---|---|
| [`mcp_trial_2`](mcp_trial_2) | First FastMCP server: one `calculate` tool (nCr / nPr), used to learn how a client discovers and calls tools over stdio. |
| [`MCP_STORE`](MCP_STORE) | A shop run entirely through Claude Desktop: separate User, Seller and Buyer MCP servers sharing a MongoDB database. See its [README](MCP_STORE/README.md) for the design. |
| [`mcp-server-final`](mcp-server-final) | The internship's final version (June 2025): separate auth, seller and buyer MCP servers on MongoDB Atlas, with email-based login, product IDs, orders and payments, packaged with Docker. |

Built with Python, the MCP Python SDK (FastMCP, v1.x), PyMongo, uv and Docker.

The commits from May–June 2025 are the original internship work. The December 2026
commits are a later review of `MCP_STORE`: atomic checkout with rollback, hashed
passwords and session tokens, and bug fixes.
