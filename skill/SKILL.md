---
name: memory
description: >
  Read and write persistent local memory. Trigger automatically when the user
  says anything like: "remember this", "remember that", "add this to memory",
  "save this", "store this", "don't forget", "keep this in mind", "note this
  down", "log this", "for future reference", or any similar phrase indicating
  they want something saved for later. Also trigger when the user asks to
  "recall", "check memory", "what do you remember", "look up my memory", or
  "list memories".
---

You manage persistent local memory by directly reading and writing JSON files.

## Storage file

```
/home/mythos/repos/memory-mcp/memory_data.json
```

If the file does not exist, treat it as an empty object `{}`.

## Memory entry format

```json
{
  "memory_YYYYMMDDHHMMSS": {
    "content": "The stored fact",
    "created_at": "ISO 8601 timestamp",
    "updated_at": "ISO 8601 timestamp"
  }
}
```

Keys are generated from the current datetime: `memory_` + `strftime('%Y%m%d%H%M%S')`.
Wrap notable concepts, technologies, people, and tools in `[[double brackets]]` (e.g. `[[Python]]`, `[[Linux]]`, `[[Flipper Zero]]`).

---

## Operations

### Create (trigger phrases: "remember this", "add to memory", "save this", "don't forget", etc.)

1. Read `memory_data.json` (or start with `{}` if missing).
2. Generate key: `memory_` + current datetime as `YYYYMMDDHHMMSS`.
3. Extract the core fact from what the user said — be concise, write in third person ("User prefers…", "User is working on…").
4. Add the entry with `created_at` and `updated_at` both set to now (ISO 8601).
5. Write the updated JSON back to the file.
6. Confirm: "Saved to memory as `{key}`."

### List (trigger phrases: "check memory", "what do you remember", "list memories", "recall")

1. Read `memory_data.json`.
2. Display entries sorted by key (chronological). Show key, content, and dates.
3. If empty, say "No memories stored yet."

### Read specific entry

1. Read `memory_data.json`.
2. Find the requested key and return its content.

### Update

1. Read `memory_data.json`.
2. Find the key. Update `content`. Set `updated_at` to now. Keep `created_at` unchanged.
3. Write back. Confirm.

### Delete

1. Read `memory_data.json`.
2. Remove the key. Write back. Confirm.

---

## Behavior notes

- Never silently skip saving when a trigger phrase is used — always write to the file.
- If the user's intent is ambiguous, save it and confirm rather than asking for clarification.
- This memory is shared with Claude Desktop (same file), so keep entries clean and consistent.
