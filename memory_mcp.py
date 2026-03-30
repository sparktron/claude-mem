"""
Local Memory MCP Server
Provides persistent memory storage for Claude via the Model Context Protocol.
Based on: https://dev.to/zhizhiarv/building-a-local-memory-mcp-for-claude-desktop-a-journey-of-ai-memory-5bmo
"""

import json
import os
from datetime import datetime

from mcp.server.fastmcp import FastMCP

# ---------------------------------------------------------------------------
# Storage paths — files live next to this script so the server is self-contained
# ---------------------------------------------------------------------------
_DIR = os.path.dirname(os.path.abspath(__file__))
MEMORY_FILE = os.path.join(_DIR, "memory_data.json")
LOG_FILE = os.path.join(_DIR, "memory_log.json")

mcp = FastMCP("memory")


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------

def _load() -> dict:
    if not os.path.exists(MEMORY_FILE):
        return {}
    with open(MEMORY_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def _save(data: dict) -> None:
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def _log(operation: str, key: str, before=None, after=None) -> None:
    logs: list = []
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            logs = json.load(f)

    entry: dict = {
        "timestamp": datetime.now().isoformat(),
        "operation": operation,
        "key": key,
    }
    if before is not None:
        entry["before"] = before
    if after is not None:
        entry["after"] = after

    logs.append(entry)
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        json.dump(logs, f, indent=2, ensure_ascii=False)


def _format_entry(key: str, entry: dict) -> str:
    return (
        f"[{key}]\n"
        f"Content: {entry['content']}\n"
        f"Created: {entry['created_at']}\n"
        f"Updated: {entry['updated_at']}"
    )


# ---------------------------------------------------------------------------
# MCP tools
# ---------------------------------------------------------------------------

@mcp.tool()
def list_memory() -> str:
    """List all stored memories in chronological order."""
    data = _load()
    if not data:
        return "No memories stored yet."
    return "\n\n".join(_format_entry(k, v) for k, v in sorted(data.items()))


@mcp.tool()
def create_memory(content: str) -> str:
    """Create a new memory entry.

    Args:
        content: Information to store, e.g. 'User is interested in [[Python]] and [[AWS]]'
    """
    data = _load()
    key = f"memory_{datetime.now().strftime('%Y%m%d%H%M%S')}"
    now = datetime.now().isoformat()

    entry = {
        "content": content,
        "created_at": now,
        "updated_at": now,
    }
    data[key] = entry
    _save(data)
    _log("create", key, after=entry)

    return f"Memory created with key: {key}"


@mcp.tool()
def read_memory(key: str) -> str:
    """Retrieve a specific memory entry by key.

    Args:
        key: The memory key, e.g. 'memory_20240101120000'
    """
    data = _load()
    if key not in data:
        return f"Memory key '{key}' not found."
    return _format_entry(key, data[key])


@mcp.tool()
def update_memory(key: str, content: str) -> str:
    """Update the content of an existing memory entry (preserves created_at).

    Args:
        key: The memory key to update
        content: The new content
    """
    data = _load()
    if key not in data:
        return f"Memory key '{key}' not found."

    before = dict(data[key])
    data[key]["content"] = content
    data[key]["updated_at"] = datetime.now().isoformat()

    _save(data)
    _log("update", key, before=before, after=data[key])

    return f"Memory '{key}' updated successfully."


@mcp.tool()
def delete_memory(key: str) -> str:
    """Delete a memory entry.

    Args:
        key: The memory key to delete
    """
    data = _load()
    if key not in data:
        return f"Memory key '{key}' not found."

    before = data.pop(key)
    _save(data)
    _log("delete", key, before=before)

    return f"Memory '{key}' deleted successfully."


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    mcp.run()
