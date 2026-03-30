# memory-mcp

Local persistent memory server for Claude Desktop via MCP.
Based on: https://dev.to/zhizhiarv/building-a-local-memory-mcp-for-claude-desktop-a-journey-of-ai-memory-5bmo

## Tools

| Tool | Description |
|---|---|
| `list_memory` | List all stored memories |
| `create_memory(content)` | Create a new memory entry |
| `read_memory(key)` | Read a specific entry by key |
| `update_memory(key, content)` | Update content (preserves `created_at`) |
| `delete_memory(key)` | Delete an entry |

Keys are auto-generated as `memory_YYYYMMDDHHMMSS`.

## Setup

### 1. Install dependency (on your Mac)

```bash
pip install mcp
```

### 2. Get your Python path

```bash
which python3
# e.g. /usr/local/bin/python3  or  /opt/homebrew/bin/python3
```

Make sure it's the same Python that has `mcp` installed (`pip show mcp`).

### 3. Configure Claude Desktop

Edit `~/Library/Application Support/Claude/claude_desktop_config.json`.
If the file doesn't exist, create it. Merge in the `mcpServers` block:

```json
{
  "mcpServers": {
    "memory": {
      "command": "/usr/local/bin/python3",
      "args": ["/Users/YOUR_USERNAME/repos/memory-mcp/memory_mcp.py"]
    }
  }
}
```

> **Note:** Use the full absolute path for both `command` and `args` — `~` is not expanded.

### 4. Restart Claude Desktop

Quit and reopen Claude Desktop. The memory tools will appear in the tool picker.

## Storage

Data is written to two files next to `memory_mcp.py`:

- `memory_data.json` — the memory store
- `memory_log.json` — audit log of all create/update/delete operations

## Usage tips

- Wrap concepts in `[[double brackets]]` (e.g. `[[Python]]`, `[[AWS]]`) if you use Obsidian — they become links automatically.
- Tell Claude: *"Remember that I prefer X"* and it will call `create_memory` for you.
- At the start of a session: *"Check your memory for anything relevant about me."*
