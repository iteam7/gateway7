"""Verify an actual OpenCode V2 tool cycle through Gateway7 without provider spending.

The production OpenAI adapter is exercised against an injected fragmented SSE transport.
Only synthetic credentials and a temporary local text fixture are used.
"""

from __future__ import annotations

import argparse
import asyncio
from collections.abc import Iterator
from contextlib import contextmanager
import hashlib
import importlib
import json
import os
from pathlib import Path
import re
import secrets
import shutil
import socket
import subprocess
import tempfile
import threading
import time
from typing import Any
from unittest.mock import patch

import httpx
import uvicorn
from cryptography.fernet import Fernet
from fastapi import FastAPI
from starlette.types import ASGIApp, Receive, Scope, Send

from gateway7.analytics import Analytics
from gateway7.config import GatewayConfig, load_config
from gateway7.opencode import opencode_config as connection_profile
from gateway7.providers import HTTPProvider
from gateway7.telemetry import Telemetry

MARKER = "GATEWAY7_AGENT_OK"
FIXTURE_NAME = "agent-fixture.txt"
PROVIDER_KEY = "gateway7-synthetic-opencode-provider"
BLOCKED_TERM = "GATEWAY7_BLOCKED_ARGUMENT"
DEFAULT_MODEL = "gpt-4.1"
MODELS = (DEFAULT_MODEL, "gpt-4.1-mini")
ISOLATION_ERROR = "OpenCode smoke cannot exclude inherited configuration"
MANAGED_PINNED_VERSION = "opencode v2.3.2"
REPOSITORY = Path(__file__).resolve().parents[1]
BODY_CAP = 10 * 1024 * 1024
PREVIOUS_BODY_CAP = 65_536
READ_CALL_ID = "call_gateway7_read"


class Fragments(httpx.AsyncByteStream):
    def __init__(self, body: bytes) -> None:
        self.body = body

    async def __aiter__(self):
        # Deliberately split UTF-8/JSON/SSE records independently of event boundaries.
        for offset in range(0, len(self.body), 17):
            await asyncio.sleep(0)
            yield self.body[offset : offset + 17]


def assert_tool_result_replayed(body: dict[str, Any], fixture: Path, output: str) -> None:
    messages = body["messages"]
    results = [message for message in messages if message["role"] == "tool"]
    assert len(results) == 1, "Expected exactly one replayed tool result"
    result = results[0]
    assert result["tool_call_id"] == "call_gateway7_read", "Tool result lost its call ID"
    assert output and output in result["content"], "Actual read output was not replayed"
    calls = [message for message in messages if message.get("tool_calls")]
    assert len(calls) == 1, "Expected the original assistant tool call in replay"
    assert calls[0]["role"] == "assistant"
    assert len(calls[0]["tool_calls"]) == 1
    call = calls[0]["tool_calls"][0]
    assert call["id"] == result["tool_call_id"] and call["type"] == "function"
    assert call["function"]["name"] == "read"
    assert json.loads(call["function"]["arguments"]) == {"path": str(fixture)}
    assert messages.index(calls[0]) < messages.index(result), "Tool result preceded its call"


def fixture_transport(
    fixture: Path, captured: list[dict[str, Any]], model: str = DEFAULT_MODEL
) -> httpx.MockTransport:
    def respond(request: httpx.Request) -> httpx.Response:
        assert str(request.url) == "https://api.openai.com/v1/chat/completions"
        assert request.headers["authorization"] == "Bearer " + PROVIDER_KEY
        body = json.loads(request.content)
        captured.append(body)
        assert len(captured) <= 2, "Unexpected extra provider request"
        assert body["model"] == model
        assert body["stream"] is True
        assert body["stream_options"] == {"include_usage": True}
        assert body["parallel_tool_calls"] is False
        results = [message for message in body["messages"] if message["role"] == "tool"]
        if len(captured) == 2:
            assert_tool_result_replayed(body, fixture, MARKER)
            content: dict[str, Any] = {"content": MARKER}
            finish = "stop"
        else:
            assert not results, "The first request must not contain a tool result"
            read = next(tool for tool in body["tools"] if tool["function"]["name"] == "read")
            assert "path" in read["function"]["parameters"]["properties"]
            # Tool arguments arrive across multiple deltas, as real providers send them.
            arguments = json.dumps({"path": str(fixture)})
            midpoint = len(arguments) // 2
            content = {
                "tool_calls": [
                    {
                        "index": 0,
                        "id": "call_gateway7_read",
                        "type": "function",
                        "function": {"name": "read", "arguments": arguments[:midpoint]},
                    }
                ]
            }
            remainder = {
                "tool_calls": [{"index": 0, "function": {"arguments": arguments[midpoint:]}}]
            }
            finish = "tool_calls"
        envelope = {
            "id": "chatcmpl-gateway7-synthetic",
            "object": "chat.completion.chunk",
            "created": int(time.time()),
            "model": model,
        }

        def event(delta: dict[str, Any], reason: str | None = None) -> dict[str, Any]:
            return {
                **envelope,
                "choices": [{"index": 0, "delta": delta, "finish_reason": reason}],
            }

        events = [event({"role": "assistant"}), event(content)]
        if len(captured) == 1:
            events.append(event(remainder))
        events.extend(
            [
                event({}, finish),
                {
                    **envelope,
                    "choices": [],
                    "usage": {"prompt_tokens": 20, "completion_tokens": 10, "total_tokens": 30},
                },
            ]
        )
        encoded = (
            "".join("data: " + json.dumps(item) + "\n\n" for item in events) + "data: [DONE]\n\n"
        ).encode()
        return httpx.Response(
            200,
            headers={"Content-Type": "text/event-stream"},
            stream=Fragments(encoded),
        )

    return httpx.MockTransport(respond)


def opencode_config(
    base_url: str, model: str = DEFAULT_MODEL, *, responses: bool = False
) -> dict[str, Any]:
    profile = connection_profile(base_url, model, responses=responses)
    if responses:
        profile["permissions"] = [
            {"action": "*", "resource": "*", "effect": "deny"},
            {"action": "read", "resource": FIXTURE_NAME, "effect": "allow"},
        ]
    provider = profile["providers"]["gateway7"]
    provider["name"] = "Gateway7 synthetic"
    provider["models"][model]["name"] = "Gateway7 fixture"
    profile["agents"]["gateway7-smoke"] = {
        "mode": "primary",
        "model": profile["model"],
        "system": "Read the requested local file with read, then return its control string.",
        "permissions": profile["permissions"],
        "steps": 3,
    }
    return profile


def isolated_environment(directory: Path, client_token: str | None = None) -> dict[str, str]:
    # Inherit nothing: do not even inspect provider credentials, proxy values,
    # config overrides or PWD from the caller's environment.
    environment = {"PATH": os.defpath}
    for key, name in (
        ("HOME", "home"),
        ("XDG_CONFIG_HOME", "config"),
        ("XDG_DATA_HOME", "data"),
        ("XDG_CACHE_HOME", "cache"),
        ("XDG_STATE_HOME", "state"),
        ("OPENCODE_TEST_HOME", "home"),
        ("TMPDIR", "tmp"),
    ):
        target = directory / name
        target.mkdir(parents=True, exist_ok=True)
        environment[key] = str(target)
    # Update controls are global-only in V2, not project settings.
    global_config = directory / "config" / "opencode"
    global_config.mkdir(exist_ok=True)
    (global_config / "opencode.json").write_text(
        json.dumps({"$schema": "https://opencode.ai/config.json", "update": "disable"}),
        encoding="utf-8",
    )
    environment["OPENCODE_DISABLE_MODELS_FETCH"] = "1"
    environment["OPENCODE_DISABLE_FREE_MODELS"] = "1"
    environment["OPENCODE_DISABLE_CLAUDE_CODE"] = "1"
    if client_token is not None:
        environment["GATEWAY7_CLIENT_TOKEN"] = client_token
    return environment


def ensure_no_ancestor_configs(directory: Path) -> None:
    """Reject discovered ancestor configuration using metadata, never file contents.

    This preflight requires stable, trusted ancestors and a trusted CLI/system
    configuration. It is not a filesystem or network sandbox.
    """
    try:
        # V2 discovers configs through the filesystem root, not just the repo root.
        for ancestor in directory.resolve(strict=True).parents:
            for name in (
                "opencode.json",
                "opencode.jsonc",
                ".opencode/opencode.json",
                ".opencode/opencode.jsonc",
                # File-based plugins and agents can also be discovered here.
                ".opencode",
            ):
                try:
                    (ancestor / name).lstat()
                except FileNotFoundError:
                    continue
                raise SystemExit(ISOLATION_ERROR)
    except (OSError, RuntimeError):
        # Missing access or unresolved symlinks cannot establish isolation either.
        raise SystemExit(ISOLATION_ERROR) from None


def run_opencode(
    binary: str,
    project: Path,
    fixture: Path,
    token: str,
    model: str,
    base_url: str,
    *,
    responses: bool = False,
) -> tuple[int, list[dict[str, Any]], list[str], list[dict[str, Any]]]:
    (project / "opencode.json").write_text(
        json.dumps(opencode_config(base_url + "/v1", model, responses=responses), indent=2),
        encoding="utf-8",
    )
    relative_path = fixture.relative_to(project).as_posix()
    prompt = f"Read {relative_path} using read, then return only the exact control string inside the file."
    if responses:
        # JSON-escaped tabs fill the wire body without consuming much agent context.
        prompt += (
            "\n\nIgnore this synthetic padding:\n" + ("\t" * 128 + "\n") * 260 + "End padding."
        )
    command = [
        binary,
        "--standalone",
        "run",
        "--model",
        f"gateway7/{model}",
        "--agent",
        "gateway7-smoke",
        "--format",
        "json",
        "--title",
        "Gateway7 synthetic tool cycle",
        prompt,
    ]
    environment = isolated_environment(project.parent, token)
    ensure_no_ancestor_configs(project)
    result = subprocess.run(
        command,
        cwd=project,
        env=environment,
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    events = [json.loads(line) for line in result.stdout.splitlines() if line.startswith("{")]
    calls = [event for event in events if event.get("type") == "tool_use"]
    texts = [event["part"]["text"] for event in events if event.get("type") == "text"]
    errors = [event for event in events if event.get("type") == "error"]
    return result.returncode, calls, texts, errors


def run_scenario(
    binary: str, directory: Path, *, denied: bool, model: str = DEFAULT_MODEL
) -> dict[str, Any]:
    directory = directory.resolve()
    directory.mkdir()
    client_token = secrets.token_urlsafe(32)
    project = directory / "project"
    project.mkdir()
    ensure_no_ancestor_configs(project)
    filename = f"{BLOCKED_TERM}.txt" if denied else "agent-fixture.txt"
    fixture = project / filename
    fixture.write_text(MARKER + "\n", encoding="utf-8")
    captured: list[dict[str, Any]] = []
    config = GatewayConfig.model_validate(
        {
            "provider": {
                "kind": "openai",
                "model": model,
                "key_env": "GATEWAY7_SMOKE_PROVIDER",
            },
            "auth": {
                "enabled": True,
                "clients": {"smoke": {"token_env": "GATEWAY7_SMOKE_CLIENT", "models": [model]}},
            },
            "limits": {"request_timeout_seconds": 30.0},
            "plugins": {
                "guard": {
                    "module": "gateway7.plugins.content_policy",
                    "settings": {"terms": [BLOCKED_TERM], "phase": "response", "action": "block"},
                }
            },
            "middleware": ["guard"],
        }
    )
    environment = {
        "GATEWAY7_SMOKE_PROVIDER": PROVIDER_KEY,
        "GATEWAY7_SMOKE_CLIENT": client_token,
    }
    transport = fixture_transport(fixture, captured, model)
    with (
        patch.dict(os.environ, environment, clear=True),
        gateway_server(config, transport) as (
            _,
            base_url,
            app,
        ),
    ):
        returncode, calls, texts, errors = run_opencode(
            binary, project, fixture, client_token, model, base_url
        )
        policy_denials = sum(
            sample.value
            for family in app.state.metrics.registry.collect()
            for sample in family.samples
            if sample.name == "gateway7_middleware_steps_total"
            and sample.labels
            == {"middleware": "guard", "phase": "response", "outcome": "policy_denied"}
        )
        if denied:
            assert len(captured) == 1, "Denied tool call unexpectedly continued the agent cycle"
            assert not calls, "OpenCode executed a tool that the response policy denied"
            assert not texts, "OpenCode received final text from a policy-denied response"
            assert errors, "OpenCode did not report the policy denial"
            assert policy_denials == 1, "The failure did not originate in the response policy"
        else:
            assert returncode == 0, "OpenCode failed the normal tool cycle"
            assert not errors, "OpenCode reported an error during the normal tool cycle"
            assert len(captured) == 2, "Expected tool-call and final-answer provider requests"
            assert len(calls) == 1 and calls[0]["part"]["tool"] == "read"
            assert calls[0]["part"]["state"]["status"] == "completed"
            tool_output = calls[0]["part"]["state"]["output"]
            assert MARKER in tool_output
            assert_tool_result_replayed(captured[1], fixture, tool_output)
            assert texts == [MARKER], "The final answer did not match the file's control string"
            assert policy_denials == 0, "Allowed response unexpectedly triggered the policy"
        return {
            "scenario": "policy_denies_before_tool_execution" if denied else "read_tool_round_trip",
            "model": model,
            "passed": True,
            "provider_requests": len(captured),
            "provider_stream": all(body["stream"] is True for body in captured),
            "fragment_bytes": 17,
            "tools_executed": len(calls),
            "tool_result_replayed": not denied,
            "final_text": texts,
            "client_errors": len(errors),
            "response_policy_denials": int(policy_denials),
        }


def native_fixture(fixture: Path, captured: list[dict[str, Any]]) -> httpx.MockTransport:
    """Provide wire events independently of Gateway7's encoder and parser."""

    def respond(request: httpx.Request) -> httpx.Response:
        assert request.method == "POST"
        assert str(request.url) == "https://api.openai.com/v1/responses"
        assert request.headers["authorization"] == "Bearer " + PROVIDER_KEY
        body = json.loads(request.content)
        captured.append(body)
        turn = len(captured)
        assert turn <= 2, "Unexpected extra provider request"
        events: list[dict[str, Any]] = []

        def add(kind: str, **fields: Any) -> None:
            events.append({"type": "response." + kind, "sequence_number": len(events), **fields})

        response = {
            "id": f"resp_gateway7_{turn}",
            "object": "response",
            "created_at": 1800000000,
            "model": body["model"],
            "status": "in_progress",
            "output": [],
            "store": False,
            "parallel_tool_calls": False,
            "tools": body["tools"],
            "tool_choice": body.get("tool_choice", "auto"),
            "usage": None,
        }
        add("created", response=response)
        item_id = "fc_gateway7_read" if turn == 1 else "msg_gateway7_done"
        ref = {"output_index": 0, "item_id": item_id}
        if turn == 1:
            arguments = json.dumps({"path": str(fixture)})
            item: dict[str, Any] = {
                "type": "function_call",
                "id": item_id,
                "call_id": READ_CALL_ID,
                "name": "read",
                "status": "in_progress",
                "arguments": "",
            }
            add("output_item.added", output_index=0, item=item)
            midpoint = len(arguments) // 2
            for fragment in (arguments[:midpoint], arguments[midpoint:]):
                add("function_call_arguments.delta", **ref, delta=fragment, obfuscation="synthetic")
            add("function_call_arguments.done", **ref, arguments=arguments)
            item = {**item, "arguments": arguments, "status": "completed"}
        else:
            item = {
                "type": "message",
                "id": item_id,
                "role": "assistant",
                "status": "in_progress",
                "content": [],
            }
            add("output_item.added", output_index=0, item=item)
            part = {"type": "output_text", "text": "", "annotations": []}
            add("content_part.added", **ref, content_index=0, part=part)
            add(
                "output_text.delta",
                **ref,
                content_index=0,
                delta=MARKER,
                obfuscation="synthetic",
                logprobs=[],
            )
            add("output_text.done", **ref, content_index=0, text=MARKER, logprobs=[])
            part = {**part, "text": MARKER}
            add("content_part.done", **ref, content_index=0, part=part)
            item = {**item, "content": [part], "status": "completed"}
        add("output_item.done", output_index=0, item=item)
        add(
            "completed",
            response={
                **response,
                "status": "completed",
                "output": [item],
                "usage": {
                    "input_tokens": 20,
                    "output_tokens": 10,
                    "total_tokens": 30,
                    "input_tokens_details": {
                        "cached_tokens": 0,
                        "cache_write_tokens": 5,
                        "cache_write_tokens_details": {
                            "ttl_12h_tokens": 2,
                            "ttl_30m_tokens": 3,
                        },
                    },
                },
            },
        )
        encoded = "".join(
            f"event: {event['type']}\ndata: {json.dumps(event)}\n\n" for event in events
        )
        return httpx.Response(
            200, headers={"Content-Type": "text/event-stream"}, stream=Fragments(encoded.encode())
        )

    return httpx.MockTransport(respond)


def assert_native_replay(body: dict[str, Any], fixture: Path, tool_output: str) -> None:
    history = body["input"]
    calls = [item for item in history if item["type"] == "function_call"]
    results = [item for item in history if item["type"] == "function_call_output"]
    assert len(calls) == len(results) == 1
    call, result = calls[0], results[0]
    assert call["call_id"] == result["call_id"] == READ_CALL_ID
    assert call["name"] == "read" and json.loads(call["arguments"]) == {"path": str(fixture)}
    assert history.index(call) < history.index(result)
    output = result["output"]
    if isinstance(output, list):
        output = "".join(part["text"] for part in output if part["type"] == "input_text")
    assert tool_output and tool_output in output, "Actual read output was not replayed"


@contextmanager
def disposable_postgres(directory: Path) -> Iterator[dict[str, str]]:
    """Run just the managed Compose PostgreSQL service in a fresh local project."""
    overlay = directory / "postgres-loopback.yaml"
    overlay.write_text('services:\n  postgres:\n    ports: ["127.0.0.1::5432"]\n', encoding="utf-8")
    environment = {
        "PATH": os.environ.get("PATH", os.defpath),
        "HOME": str(Path.home()),
        "GATEWAY7_POSTGRES_PASSWORD": secrets.token_urlsafe(32),
    }
    docker = shutil.which("docker", path=environment["PATH"])
    if docker is None:
        raise RuntimeError("The managed Responses smoke requires Docker Compose")
    endpoint = subprocess.run(
        [docker, "context", "inspect", "--format", "{{.Endpoints.docker.Host}}"],
        env=environment,
        check=True,
        capture_output=True,
        text=True,
        timeout=10,
    ).stdout.strip()
    socket_path = Path(endpoint.removeprefix("unix://"))
    if not (
        endpoint.startswith("unix://") and socket_path.is_absolute() and socket_path.is_socket()
    ):
        raise RuntimeError("Select a local Docker context using an absolute Unix socket")
    command = [
        docker,
        "--host",
        endpoint,
        "compose",
        "--env-file",
        "/dev/null",
        "-p",
        "gateway7-opencode-" + secrets.token_hex(8),
        "-f",
        "compose.yaml",
        "-f",
        "compose.admin.yaml",
        "-f",
        str(overlay),
    ]

    def compose(*args: str, capture: bool = False) -> str:
        result = subprocess.run(
            [*command, *args],
            env=environment,
            cwd=REPOSITORY,
            check=True,
            stdout=subprocess.PIPE if capture else subprocess.DEVNULL,
            text=True,
            timeout=180,
        )
        return result.stdout.strip() if capture else ""

    try:
        compose("up", "--detach", "--wait", "--wait-timeout", "60", "postgres")
        host, _, port = compose("port", "postgres", "5432", capture=True).rpartition(":")
        if (
            host != "127.0.0.1"
            or not re.fullmatch(r"[0-9]{1,5}", port)
            or not 1 <= int(port) <= 65535
        ):
            raise RuntimeError("PostgreSQL fixture is not on a valid loopback port")
        yield {
            "GATEWAY7_DATABASE_URL": f"postgresql://gateway7@{host}:{port}/gateway7",
            "PGPASSWORD": environment["GATEWAY7_POSTGRES_PASSWORD"],
        }
    finally:
        compose("down", "--volumes")


def observe_responses_lengths(app: ASGIApp, lengths: list[int | None]) -> ASGIApp:
    """Record only the declared inbound length, without reading the request body."""

    async def observed(scope: Scope, receive: Receive, send: Send) -> None:
        if (
            scope["type"] == "http"
            and scope["method"] == "POST"
            and scope["path"] == "/v1/responses"
        ):
            header = next(
                (value for name, value in scope["headers"] if name == b"content-length"), b""
            )
            lengths.append(int(header) if header.isdigit() else None)
        await app(scope, receive, send)

    return observed


@contextmanager
def gateway_server(
    config: GatewayConfig,
    transport: httpx.MockTransport,
    *,
    responses_lengths: list[int | None] | None = None,
) -> Iterator[tuple[httpx.Client, str, FastAPI]]:
    # Inject only the transport while preserving the production adapter and its fixed HTTPS origin.
    app_module = importlib.import_module("gateway7.app")
    with (
        patch.object(
            app_module,
            "build_provider",
            lambda provider_config, key: HTTPProvider(provider_config, key, transport=transport),
        ),
        socket.socket() as listener,
    ):
        listener.bind(("127.0.0.1", 0))
        base_url = f"http://127.0.0.1:{listener.getsockname()[1]}"
        app = app_module.create_app(
            config=config, telemetry=Telemetry.disabled(), analytics=Analytics.disabled()
        )
        ingress = (
            app if responses_lengths is None else observe_responses_lengths(app, responses_lengths)
        )
        server = uvicorn.Server(uvicorn.Config(ingress, access_log=False, log_level="critical"))
        thread = threading.Thread(target=server.run, kwargs={"sockets": [listener]}, daemon=True)
        thread.start()
        try:
            with httpx.Client(base_url=base_url, trust_env=False, timeout=5) as client:
                deadline = time.monotonic() + 10
                while thread.is_alive() and time.monotonic() < deadline:
                    try:
                        if client.get("/ready", timeout=0.5).status_code == 200:
                            break
                    except httpx.HTTPError:
                        pass
                    time.sleep(0.03)
                else:
                    raise AssertionError("Gateway7 did not become ready")
                yield client, base_url, app
        finally:
            server.should_exit = True
            thread.join(timeout=10)
            assert not thread.is_alive(), "Gateway7 did not stop"


def create_scoped_client(client: httpx.Client, operator_token: str, model: str) -> str:
    headers = {"Authorization": "Bearer " + operator_token, "X-Gateway7-Operator": "true"}
    snapshot = client.get("/operator/state", headers=headers).raise_for_status().json()
    assert snapshot["usage"]["scope"] == "persistent"
    assert snapshot["gateway"]["default_model"] == model
    assert snapshot["gateway"]["allowed_models"] == [model]
    response = client.post(
        "/operator/clients",
        headers={**headers, "If-Match": str(snapshot["revision"])},
        json={"id": "opencode_smoke", "models": [model], "default_model": model},
    )
    assert response.status_code == 201, "Managed client creation failed"
    created = response.json()
    assert created["client"]["models"] == created["client"]["effective_models"] == [model]
    assert created["client"]["default_model"] == model
    return created["token"]


def check_managed_access(client: httpx.Client, token: str, model: str) -> None:
    assert client.get("/v1/models").status_code == 401
    auth = {"Authorization": "Bearer " + token}
    catalog = client.get("/v1/models", headers=auth).raise_for_status().json()
    assert [item["id"] for item in catalog["data"]] == [model]
    response = client.post(
        "/v1/responses", headers=auth, json={"model": "disallowed-model", "input": "synthetic"}
    )
    assert response.status_code == 403 and response.json()["error"]["code"] == "model_forbidden"


def check_managed_body_boundary(client: httpx.Client, token: str) -> None:
    for length, status, code in (
        (BODY_CAP, 400, "invalid_request"),
        (BODY_CAP + 1, 413, "body_too_large"),
    ):
        response = client.post(
            "/v1/responses",
            headers={"Authorization": "Bearer " + token, "Content-Type": "application/json"},
            content=b" " * length,
        )
        assert response.status_code == status and response.json()["error"]["code"] == code


def run_managed_responses(binary: str, directory: Path, model: str) -> dict[str, Any]:
    project = directory / "project"
    project.mkdir(parents=True)
    ensure_no_ancestor_configs(project)
    fixture = project / FIXTURE_NAME
    fixture.write_text(MARKER + "\n", encoding="utf-8")
    unlisted = project / "other" / FIXTURE_NAME
    unlisted.parent.mkdir()
    unlisted_marker = "GATEWAY7_UNLISTED_FIXTURE"
    unlisted.write_text(unlisted_marker + "\n", encoding="utf-8")
    default = load_config(REPOSITORY / "config" / "admin-postgres.yaml")
    assert default.limits.max_body_bytes == BODY_CAP, (
        "The checked-in managed profile must use 10 MiB"
    )
    config = default.model_copy(
        update={
            "provider": default.provider.model_copy(
                update={"model": model, "allowed_models": [model]}
            ),
        }
    )
    operator_token = secrets.token_urlsafe(32)
    captured: list[dict[str, Any]] = []
    inbound_lengths: list[int | None] = []
    transport = native_fixture(fixture, captured)
    with (
        disposable_postgres(directory) as database,
        patch.dict(
            os.environ,
            {
                **database,
                "OPENAI_API_KEY": PROVIDER_KEY,
                "GATEWAY7_OPERATOR_TOKEN": operator_token,
                "GATEWAY7_CONTROL_KEY": Fernet.generate_key().decode(),
            },
            clear=True,
        ),
    ):
        with gateway_server(config, transport) as (client, _, _app):
            token = create_scoped_client(client, operator_token, model)
            check_managed_access(client, token, model)
            check_managed_body_boundary(client, token)
        assert not captured, "Managed access probes unexpectedly contacted the provider"
        with gateway_server(config, transport, responses_lengths=inbound_lengths) as (
            client,
            base_url,
            _app,
        ):
            check_managed_access(client, token, model)
            inbound_lengths.clear()  # Exclude the disallowed-model access probe.
            returncode, calls, texts, errors = run_opencode(
                binary, project, fixture, token, model, base_url, responses=True
            )
        for body in captured:
            assert body["model"] == model and body["stream"] is True and "messages" not in body
            assert body["max_output_tokens"] == 1024, "Native output cap did not reach the provider"
            assert body["include"] == [], "Native request did not exclude encrypted reasoning"
            assert body["stream_options"]["include_obfuscation"] is True
            assert body["parallel_tool_calls"] is False and body["store"] is False
        assert returncode == 0 and not errors, "OpenCode reported a native cycle failure"
        assert len(captured) == 2, "Expected tool-call and final-answer native provider requests"
        assert len(inbound_lengths) == 2 and all(
            length is not None and PREVIOUS_BODY_CAP < length <= BODY_CAP
            for length in inbound_lengths
        ), "Each native OpenCode request must exceed 64 KiB at the gateway ingress"
        assert not any(item["type"] == "function_call_output" for item in captured[0]["input"])
        assert any(tool.get("name") == "read" for tool in captured[0]["tools"])
        assert len(calls) == 1 and calls[0]["part"]["tool"] == "read", (
            "OpenCode did not execute exactly one native read tool call"
        )
        state = calls[0]["part"]["state"]
        assert state["status"] == "completed" and MARKER in state["output"]
        assert_native_replay(captured[1], fixture, state["output"])
        assert texts == [MARKER]

        denied_requests: list[dict[str, Any]] = []
        with gateway_server(config, native_fixture(unlisted, denied_requests)) as (_, url, _app):
            _, denied_calls, denied_texts, denied_errors = run_opencode(
                binary, project, unlisted, token, model, url, responses=True
            )
        assert len(denied_calls) == 1 and denied_calls[0]["part"]["tool"] == "read"
        denied_state = denied_calls[0]["part"]["state"]
        assert (
            denied_state["status"] == "error" and denied_state["error"] == "Permission denied: read"
        )
        assert len(denied_requests) == 2, "Expected the rejected tool result to be replayed"
        assert_native_replay(denied_requests[1], unlisted, denied_state["error"])
        assert unlisted_marker not in json.dumps(
            [denied_requests, denied_calls, denied_texts, denied_errors]
        ), "The unlisted file's contents left the tool boundary"
    return {
        "scenario": "managed_postgres_responses_read_tool_round_trip",
        "passed": True,
        "body_cap_bytes": BODY_CAP,
        "inbound_content_lengths_bytes": inbound_lengths,
        "scoped_client_persisted": True,
        "provider_requests": 2,
        "provider_stream": True,
        "max_output_tokens": 1024,
        "fragment_bytes": 17,
        "tools_executed": 1,
        "tool_result_replayed": True,
        "unlisted_read_denied": True,
        "unlisted_read_provider_requests": len(denied_requests),
        "final_text": texts,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--opencode", default="opencode2", help="Path to an installed OpenCode V2 CLI"
    )
    parser.add_argument(
        "--report", type=Path, help="Optional path for the synthetic verification report"
    )
    parser.add_argument(
        "--model", choices=MODELS, default=DEFAULT_MODEL, help="Synthetic upstream model ID"
    )
    parser.add_argument(
        "--managed-responses",
        action="store_true",
        help="Run the native tool cycle with a disposable local Docker PostgreSQL fixture",
    )
    arguments = parser.parse_args()
    binary = shutil.which(arguments.opencode)
    if binary is None:
        raise SystemExit("OpenCode V2 executable was not found; supply --opencode with its path")
    binary = str(Path(binary).absolute())
    with Path(binary).resolve().open("rb") as executable:
        digest = hashlib.file_digest(executable, "sha256").hexdigest()
    with tempfile.TemporaryDirectory(prefix="gateway7-opencode-") as temporary:
        directory = Path(temporary).resolve()
        version_directory = directory / "version"
        version_directory.mkdir()
        environment = isolated_environment(version_directory)
        ensure_no_ancestor_configs(version_directory)
        version = subprocess.run(
            [binary, "--version"],
            cwd=version_directory,
            env=environment,
            capture_output=True,
            text=True,
            timeout=10,
            check=True,
        ).stdout.strip()
        if not version.startswith("opencode v2."):
            raise SystemExit("This smoke scenario requires OpenCode V2")
        if arguments.managed_responses and version != MANAGED_PINNED_VERSION:
            raise SystemExit(f"The managed Responses smoke requires {MANAGED_PINNED_VERSION}")
        report = {
            "opencode_version": version,
            "binary_sha256": digest,
            "model": arguments.model,
            "external_provider_called": False,
            "scenarios": [run_managed_responses(binary, directory / "native", arguments.model)]
            if arguments.managed_responses
            else [
                run_scenario(binary, directory / "allowed", denied=False, model=arguments.model),
                run_scenario(binary, directory / "denied", denied=True, model=arguments.model),
            ],
        }
    output = json.dumps(report, indent=2)
    print(output)
    if arguments.report:
        arguments.report.write_text(output + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
