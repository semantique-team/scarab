# Harness & Tool Contract Checklist

## Prompt Cache & Context
- Static system prompt prefix stays byte-stable across turns.
- Volatile data (current todos, reminders, file lists) appends at the tail.
- Context compaction preserves cache prefix when possible and retains a verbatim recent tail.
- Transcript repair handles interrupted tool calls and model switches cleanly (clearing provider-specific opaque signatures when switching models).

## Tool Contracts
- One clear responsibility per tool; avoid alias sprawl in the exposed schema.
- Strict JSON Schema compatible with target providers (watch `const`, `anyOf`, optional fields).
- Mutating edits enforce read-before-edit and staleness checks; preserve line endings (CRLF/LF) and BOM.
- Output caps (lines + bytes) plus spill file for large outputs.
- Error responses are concise and tell the model how to recover in one step.

## Safety & Permissions
- Read-only agents/modes only receive read-only tools.
- Untrusted project config (hooks, MCP servers, shell commands) requires explicit trust or approval.
- Loop guards cap repeated identical failing tool calls.
