"""OpenCode V2 connection profiles for Gateway7."""

from typing import Any


def opencode_config(base_url: str, model: str, *, responses: bool = False) -> dict[str, Any]:
    package = "@opencode/ai/providers/openai-compatible"
    body: dict[str, Any] = {"parallel_tool_calls": False}
    if responses:
        package += "/responses"
        body.update(include=[], stream_options={"include_obfuscation": True})
    selector = f"gateway7/{model}"
    permissions = [
        {"action": "*", "resource": "*", "effect": "deny"},
        {"action": "read", "resource": "*", "effect": "allow"},
    ]
    return {
        "$schema": "https://opencode.ai/config.json",
        "model": selector,
        "policies": [
            {"action": "provider.use", "resource": "*", "effect": "deny"},
            {"action": "provider.use", "resource": "gateway7", "effect": "allow"},
        ],
        "providers": {
            "gateway7": {
                "package": package,
                "name": "Gateway7",
                "settings": {
                    "baseURL": base_url,
                    "apiKey": "{env:GATEWAY7_CLIENT_TOKEN}",
                },
                "body": body,
                "models": {
                    model: {
                        "name": model,
                        "limit": {"context": 32768, "output": 1024},
                        "capabilities": {"tools": True, "input": ["text"], "output": ["text"]},
                    }
                },
            }
        },
        "agents": {"title": {"model": selector}},
        "permissions": permissions,
        "plugins": [],
    }
