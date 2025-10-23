#!/usr/bin/env python3
"""Minimal MCP server stub – responds with a success payload for every request."""

import json
import sys

def main() -> None:
    for line in sys.stdin:
        try:
            request = json.loads(line)
        except json.JSONDecodeError:
            continue

        if request.get("type") == "ping":
            response = {"type": "ok", "payload": {"message": "dummy MCP server ready"}}
        else:
            response = {
                "type": "ok",
                "payload": {
                    "status": "success",
                    "details": {"message": "Replace with real MCP logic."}
                },
            }

        print(json.dumps(response), flush=True)

if __name__ == "__main__":
    main()
