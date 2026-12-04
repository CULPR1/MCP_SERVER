# MCP Store

A shop with no frontend: **Claude Desktop is the interface**. Three MCP servers
expose the store as tools, and the model picks which tool to call from the
conversation. All three share one MongoDB database (`SHOP`).

| Server | Tools |
|---|---|
| `User` | `register_user`, `user_login`, `user_logout` |
| `Seller` | `add_to_inventory`, `remove_from_inventory`, `update_item`, `searchInv` |
| `Buyer` | `search`, `ch_seller`, `add_Cart`, `list_cart`, `total_cost`, `pay_with_account`, `pay_without_account`, `clear`, `check_balance`, `edit_balance` |

Built with the MCP Python SDK (FastMCP, v1.x) over stdio, with PyMongo.

## Design

- **Authentication.** Passwords are stored as salted PBKDF2-SHA256 hashes.
  `user_login` returns a session token (stored in MongoDB with a 12-hour expiry, so
  all three server processes can check it). Buyer and seller tools take the token,
  not a user name: the server decides who the user is, so the model can't act as
  someone else even if a prompt tells it to. Old plain-text passwords are upgraded
  to hashes on the next login.
- **Checkout never half-completes.** Paying is a sequence of single-document atomic
  updates with conditions: the balance only drops if `balance >= total`, and each
  item's stock only drops if `stock >= quantity`. If any step fails, the earlier
  steps are undone and nothing is charged. This also stops overselling when two
  buyers check out the last unit at the same time. (Multi-document transactions
  would need MongoDB running as a replica set.)
- **Consistent data.** Item names are normalised (trimmed, lowercase); one stock row
  per item and seller (adding stock tops it up); unique indexes on users, stock
  rows, balance accounts and sessions; every paid order is saved in `Orders`.
- **Tool descriptions are the API.** The model only sees each tool's name,
  description and argument types, so descriptions say exactly what is needed and
  what happens on failure, and every tool returns a clear message rather than
  raising.

## Running

Needs MongoDB on `localhost:27017`. Add each server to `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "store-user":   { "command": "uv", "args": ["--directory", "C:\\path\\to\\MCP_STORE\\User",   "run", "main.py"] },
    "store-seller": { "command": "uv", "args": ["--directory", "C:\\path\\to\\MCP_STORE\\Seller", "run", "main.py"] },
    "store-buyer":  { "command": "uv", "args": ["--directory", "C:\\path\\to\\MCP_STORE\\Buyer",  "run", "main.py"] }
  }
}
```

`Buyer/balance_add.py` gives every buyer without an account a starting balance of 10000.
