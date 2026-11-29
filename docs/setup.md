# Set up and run Gateway7

Use the [quickstart](quickstart.md) for a local Docker demo with a dashboard.
This page covers Python installation, real providers and deployment settings.
Commands use Bash on Linux, macOS or Windows with WSL.

## Install from a checkout

Install Git, Python 3.12 and [uv](https://docs.astral.sh/uv/getting-started/installation/).
Gateway7 supports Python 3.11–3.13.

```sh
git clone https://github.com/iteam7/gateway7.git
cd gateway7
uv sync --locked
uv run --locked gateway7 demo
```

Leave that terminal open.
In a second terminal, enter the same checkout and send a request:

```sh
export GATEWAY7_TOKEN=gateway7-synthetic-client-token
uv run --locked gateway7 chat \
  --message 'Contact synthetic@example.com or +7 999 123-45-67; SECRET-TEST'
```

Expect the text `pong — Contact [EMAIL] or [PHONE]; [removed]`, with synthetic usage of 12 input and 4 output tokens.
The demo starts its own local provider and needs no provider key.
Press Ctrl-C in the first terminal to stop both processes.

`uv.lock` fixes the dependency versions.
Keep `--locked` so a lock mismatch produces an error instead of changing the environment silently.
After installing the Gateway7 wheel, use `gateway7` directly from any directory; the demo includes its own defaults.
See the [CLI reference](cli.md) for all commands.

## Docker Compose

Install Docker Engine or Docker Desktop with Compose v2.
From the checkout, select the synthetic demo explicitly:

```sh
docker compose -f compose.yaml config --quiet
docker compose -f compose.yaml up --build --detach --wait
```

Use the [first-request example](quickstart.md#send-your-first-request) to check the result.

| Service | Local address | Purpose |
| --- | --- | --- |
| Gateway | `http://127.0.0.1:8000` | Chat APIs, model list and health endpoints |
| Prometheus | `http://127.0.0.1:9090` | Collect and query gateway metrics |
| Grafana | `http://127.0.0.1:3000/d/gateway7-overview` | Ready-to-use monitoring dashboard |

This stack runs `gateway7 demo` with the public token `gateway7-synthetic-client-token`, even if `.env` selects a real provider.
Its synthetic provider runs inside the gateway container and listens only on loopback.
It makes no call to a real provider.

```sh
docker compose -f compose.yaml logs --tail=50 gateway
docker compose -f compose.yaml down
```

Stopping the stack keeps the named monitoring volumes.
`docker compose -f compose.yaml down --volumes` also deletes their history.
If a port is busy, stop the other local service or change the host port in `compose.yaml` and use the new address in your requests.

The gateway image runs as user 10001 with locked runtime dependencies and no development tools.
Compose gives it a read-only filesystem, a temporary `/tmp` and localhost-only published ports.
The build excludes credentials and local Python environments.
Python, uv, Prometheus and Grafana have version pins; the images are not pinned by immutable digest.

Grafana allows anonymous read-only access on localhost and creates no administrator account.
For a shared deployment, add HTTPS termination and restrict access to the monitoring network.
Chat authentication does not protect `/health`, `/ready` or `/metrics`.

## OpenCode V2

The checked scenario uses the exact package `@opencode/cli@2.2.5`, whose executable is `opencode2` and whose version output is `opencode v2.2.5`.
The `opencode-ai` package is a different release line and is not the tested V2 harness.
Gateway7 supports its OpenAI-compatible Chat route with function tools and serial calls.
The checked profile leaves the stream-mode header unset: upstream generation is streamed, but OpenCode receives SSE only after the gateway has checked the complete model response.

### Reproduce the harness check without a provider account

From a prepared Python checkout, install the pinned CLI into a disposable directory with Node.js and npm:

```sh
gateway7_opencode_tools="$(mktemp -d)"
npm install --prefix "$gateway7_opencode_tools" --no-audit --no-fund @opencode/cli@2.2.5
uv run --locked python scripts/smoke_opencode.py \
  --opencode "$gateway7_opencode_tools/node_modules/.bin/opencode2" \
  --model gpt-4.1-mini
```

The check creates its own loopback Gateway7 server, isolated `HOME`, XDG config/data/cache/state and temporary directories, and a synthetic text file.
It writes a private global OpenCode config with `update: "disable"` and constructs the child environment from scratch, including a random gateway client token as its only credential.
It does not inherit the caller's provider credentials, proxy variables, OpenCode environment overrides or working-directory variable, and it disables remote model-catalog fetching and free models.
Before version detection and each scenario's CLI launch, a metadata-only preflight checks every ancestor through the filesystem root for `opencode.json`, `opencode.jsonc`, `.opencode/opencode.json`, `.opencode/opencode.jsonc` and `.opencode` directories.
Existing candidates, including symbolic links, or inspection failures stop the check with a static error; candidate contents are never opened.
This preflight is not a filesystem or network sandbox: it requires stable, trusted ancestor directories and a trusted CLI and system configuration.
Filesystem changes between inspection and CLI startup create a time-of-check/time-of-use (TOCTOU) limitation; the check does not permanently exclude all malicious configuration.
It runs the real OpenCode binary through the production OpenAI adapter with an injected local transport; no request is sent to external OpenAI.
The provider fixture sends 17-byte HTTP fragments and splits function arguments across SSE events.
The observed 2.2.5 run with `gpt-4.1-mini` made two streamed provider requests, completed `read` once, replayed its complete actual tool output in the second request, and returned `GATEWAY7_AGENT_OK`.
The denied case put a policy term in the returned tool argument and produced one streamed provider request, zero tool executions, one client error and one response-policy denial, with no final text.
The report records the CLI version and binary hash, actual provider-stream flags and both scenario verdicts, without credentials or raw request bodies.

It verifies a real harness against synthetic upstream responses; it does not verify access to a real OpenAI model or every OpenCode release and feature.
The script accepts `--model gpt-4.1` (the default) or `--model gpt-4.1-mini`; the command above selects the observed mini scenario explicitly.
The complete native V2 profile is the `opencode_config(base_url, model)` helper in `scripts/smoke_opencode.py`.
It selects `gateway7/<model>`, sets the primary and title agents' models under `agents`, limits output to 1024 tokens, and sets provider `body.parallel_tool_calls: false`.
Provider-use policies allow only `gateway7`, and its primary agent allows file reading while denying other tool permissions.
The profile uses the native V2 `providers`, `package`, `settings`, `capabilities`, `agents` and ordered `permissions` shapes from the official [configuration](https://opencode.ai/v2/docs/config), [provider](https://opencode.ai/v2/docs/providers) and [agent](https://opencode.ai/v2/docs/agents) guides.
The [migration guide](https://opencode.ai/v2/docs/migrate-v1) maps legacy `small_model` to `agents.title.model`; new profiles should use that native field.

### Point the checked profile at your OpenAI gateway

First start the [real OpenAI configuration](#openai-with-a-env-file).
The unchanged `config/openai.yaml` already selects and allows `gpt-4.1-mini`.
If you choose `gpt-4.1` instead, change both `provider.model` and `auth.clients.developer.models`, recreate the gateway, and select the same model in the profile and CLI command.
Your OpenAI account must have access to that model.
This optional live account/model check was not exercised by the synthetic check and can incur charges, including if it fails.
Set and monitor your own per-run request/token and spending budget; the profile's output limit applies per model request, and the gateway does not enforce a run-wide billing cap.

Keep `gateway7_opencode_tools` from the installation above and run the following from the Gateway7 checkout:

```sh
export GATEWAY7_OPENCODE_HOME="$(mktemp -d)"
export GATEWAY7_OPENCODE_TOOLS="$gateway7_opencode_tools"
read -r -s -p 'Gateway client token: ' GATEWAY7_CLIENT_TOKEN
printf '\n'
export GATEWAY7_CLIENT_TOKEN
uv run --locked python - <<'PY'
import json
import os
from pathlib import Path
import subprocess
from scripts.smoke_opencode import (
    ensure_no_ancestor_configs,
    isolated_environment,
    opencode_config,
)

root = Path(os.environ["GATEWAY7_OPENCODE_HOME"]).resolve()
project = root / "project"
project.mkdir()
profile = opencode_config("http://127.0.0.1:8000/v1", model="gpt-4.1-mini")
(project / "opencode.json").write_text(json.dumps(profile, indent=2), encoding="utf-8")
(project / "agent-fixture.txt").write_text("GATEWAY7_AGENT_OK\n", encoding="utf-8")
binary = Path(os.environ["GATEWAY7_OPENCODE_TOOLS"]).resolve() / "node_modules/.bin/opencode2"
environment = isolated_environment(root, os.environ["GATEWAY7_CLIENT_TOKEN"])
ensure_no_ancestor_configs(project)
subprocess.run(
    [
        str(binary), "--standalone", "run",
        "--model", "gateway7/gpt-4.1-mini", "--agent", "gateway7-smoke",
        "--format", "json", "--title", "Gateway7 file-read check",
        "Read agent-fixture.txt with the read tool and return its control string.",
    ],
    cwd=project,
    env=environment,
    check=True,
)
PY
```

Enter the gateway client token, not `OPENAI_API_KEY`.
The generated file references `{env:GATEWAY7_CLIENT_TOKEN}` and contains no secret.
The child uses the same environment construction and ancestor-config preflight as the synthetic check, with the same trust and TOCTOU limitations; the provider key remains only on the gateway server.
The explicit model selector and standalone CLI invocation follow the V2 [models](https://opencode.ai/v2/docs/models) and [CLI](https://opencode.ai/v2/docs/cli) guides.
Check the JSON events for a completed `read` and the final marker; a text answer alone does not prove a tool round trip.
The underlying model decides whether to call a tool, so live output can differ from the deterministic fixture.
For longer coding sessions, deliberately configure sufficient request-body and overall timeout limits; the bounded profile above is a read-only integration check.
It covers only the documented buffered Chat Completions subset, not the Responses API, opt-in early text or a full coding-agent profile.

## Local managed PostgreSQL and OpenCode

This opt-in workflow uses the existing Compose base and managed PostgreSQL override, with a fresh project and private server configuration.
It uses Gateway7's default 10 MiB (10,485,760 bytes) request-body cap without changing the middleware, consent defaults or tracked deployment configuration.
For real credentials, use a trusted local Docker Engine 28 or newer (including Docker Desktop with that engine) and Compose v2.24.4 or newer.
[Older Docker Engine releases](https://docs.docker.com/engine/network/port-publishing/#publishing-ports) could expose localhost-published ports to hosts on the same network segment.
Run the commands from the checkout in Bash.

### Start the managed gateway

Use a dedicated server shell; do not enable shell tracing or print the expanded Compose configuration.
On first setup only, create a persistent owner-only directory outside the checkout and save the project's nonsecret Compose identifier.
If the directory already exists, reuse it without recreating its files, or choose a different private directory for a separate project.

```bash
umask 077
gateway7_local="$HOME/.local/share/gateway7-managed"
mkdir -p "$(dirname "$gateway7_local")"
mkdir -m 700 "$gateway7_local" &&
  printf 'gateway7-managed-%s\n' "$(openssl rand -hex 8)" > "$gateway7_local/project-name" &&
  cp config/admin-postgres.yaml "$gateway7_local/admin-postgres.yaml"
```

Leave `limits.max_body_bytes` at the shipped value unless this instance needs a lower limit.
To keep a lower cap, set `limits.max_body_bytes` in this private copy before starting or recreating the gateway; requests above it still receive HTTP 413.
If you reuse an older private copy with a lower cap, that override remains in effect.
Leave `provider.model` at `gpt-4.1-mini` or set it to the canonical model ID your account actually supports.
Set `provider.allowed_models` to a one-element list containing that exact ID (for example, `allowed_models: [gpt-4.1-mini]`).
Check that the provider account and endpoint support that model and the intended request features; this workflow does not verify live model access.
Do not add secret values to the copy.

Create a separate Compose project and image tag with a Docker-assigned host port bound to loopback; the database has no host port.
The configuration file itself must be readable by the gateway container's non-root user; its parent directory stays owner-only.

```bash
chmod 644 "$gateway7_local/admin-postgres.yaml"
cat > "$gateway7_local/compose.loopback.yaml" <<'YAML'
services:
  gateway:
    image: "${COMPOSE_PROJECT_NAME}:local"
    ports: !override
      - "127.0.0.1::8000"
YAML
```

In every fresh server shell, reuse that directory and define these helpers.
They ignore any inherited `COMPOSE_PROJECT_NAME` and refuse to run Compose, including `down --volumes`, if the saved name is missing, unreadable, or malformed.

```bash
gateway7_local="$HOME/.local/share/gateway7-managed"
gateway7_local_project_name() (
  local name extra
  export LC_ALL=C
  shopt -u nocasematch
  if {
    IFS= read -r name &&
      [[ "$name" =~ ^gateway7-managed-[a-f0-9]{16}$ ]] &&
      ! { IFS= read -r extra || [[ -n "$extra" ]]; }
  } < "$gateway7_local/project-name"; then
    printf '%s\n' "$name"
  else
    printf '%s\n' 'Missing, unreadable, or invalid Gateway7 project-name; no action taken.' >&2
    return 1
  fi
)
gateway7_local_compose() {
  local name
  name="$(gateway7_local_project_name)" || return 1
  COMPOSE_PROJECT_NAME="$name" GATEWAY_CONFIG_FILE="$gateway7_local/admin-postgres.yaml" \
    docker compose --env-file /dev/null -p "$name" \
      -f compose.yaml -f compose.admin.yaml -f "$gateway7_local/compose.loopback.yaml" "$@"
}
```

Re-enter the same credentials before starting the stack:

```bash
if gateway7_local_project_name >/dev/null; then
  unset GATEWAY7_DATABASE_URL
  export GATEWAY_KEY_ENV=OPENAI_API_KEY TELEMETRY_ENABLED=false ANALYTICS_ENABLED=false
  read -r -s -p 'OpenAI provider key: ' OPENAI_API_KEY; printf '\n'
  read -r -s -p 'Separate recovery operator token: ' GATEWAY7_OPERATOR_TOKEN; printf '\n'
  read -r -s -p 'PostgreSQL password: ' GATEWAY7_POSTGRES_PASSWORD; printf '\n'
  read -r -s -p 'Fernet key: ' GATEWAY7_CONTROL_KEY; printf '\n'
  export OPENAI_API_KEY GATEWAY7_OPERATOR_TOKEN GATEWAY7_POSTGRES_PASSWORD GATEWAY7_CONTROL_KEY

  if gateway7_local_compose up --build --detach --wait gateway &&
    gateway7_local_address="$(gateway7_local_compose port gateway 8000)"; then
    gateway7_local_url="http://$gateway7_local_address"
    curl --noproxy '*' --fail --silent --show-error "$gateway7_local_url/ready"
    printf '\nGateway URL: %s\n' "$gateway7_local_url"
  fi
fi
```

Use distinct values from a password manager, not `.env`, shell history or command-line arguments.
The recovery token must be 16–512 visible ASCII characters without spaces.
A Fernet key is 32 random bytes encoded as URL-safe base64; for a new key, generate it privately with `openssl rand -base64 32 | tr '+/' '-_'` and save it separately from the database.
Compose gives the database password to PostgreSQL and Gateway7, and gives the provider key, recovery operator token and Fernet key only to Gateway7.
Keep this shell for managing the project; launch OpenCode from a different shell with only the application token.
`/ready` confirms local startup and PostgreSQL initialization, not provider access.

### Create a scoped client

On this loopback-only instance, open `/operator/console` at the printed address and choose **Use a recovery or automation token**.
This bearer path does not use a password session; disconnect after onboarding.
For named password accounts, use the existing [local HTTPS console recipe](authentication.md#run-the-managed-console-over-local-https).
Create its private TLS files and override, then use the command below in place of that recipe's `up` command to preserve the same project and avoid starting the monitoring services.
Keep the Secure cookie setting; loopback host publication is not the direct-HTTP cookie exception.

```bash
gateway7_local_compose -f "$GATEWAY7_CONSOLE_TLS_DIR/compose.console-tls.yaml" \
  up --build --detach --wait gateway proxy
```

In **Provider & models**, confirm the **Default canonical model** matches your selected ID.
The unmodified managed sample omits `provider.allowed_models`; the private copy narrows it to one model.
Under **Gateway model access → Only listed canonical models**, confirm **Allowed canonical model IDs** lists only that exact ID.
You do not need to save provider settings, rotate the provider key, refresh the catalog, or run **Test connection** merely to create a client.
Opening this panel can query the OpenAI model catalog, but does not run inference.

Under **Users & keys**, create a dedicated application user with **Model access → Only listed models**.
Enter the single canonical ID from `provider.model` manually in **Allowed model IDs** and use the same default model.
Leave required middleware and existing budget policy in place.
Copy the generated application token when shown and hand it to the client separately.
Do not give OpenCode the operator or provider key.
For the account and key lifecycle, see [managed user administration](authentication.md#manage-users-in-the-operator-console).

### Use the opt-in native Responses profile

Use a Gateway7 build that includes the [managed Responses workflow](https://github.com/iteam7/gateway7/issues/378) and its native wire compatibility changes.
The runtime is `@opencode/ai/providers/openai-compatible/responses`; the default profile and console download still use Chat Completions.
The selected model's output cap is 1024 tokens per request, not a run-wide spending cap.
`include: []` does not request encrypted reasoning; upstream stream obfuscation stays on, including for these buffered requests.
The profile does not grant opaque or hosted-tool consent, opt into early streaming, or alter existing OpenCode policies.
Some provider models can still return opaque output on the follow-up after a tool result, which Gateway7 rejects without consent.
If your account and model support it, you can try setting that model's `body.reasoning.effort` to `"none"` under `providers.gateway7.models.<canonical ID>` in the private profile.
This is a model-specific compatibility option, not a global override or evidence that a full live CLI tool cycle works.

Use a separate client shell from the Python checkout.
The managed Responses smoke pins `@opencode/cli@2.3.2`, independently of the earlier Chat smoke's `2.2.5` example.
With Node.js and npm installed, create the private tool directory and install that exact package:

```bash
export GATEWAY7_OPENCODE_TOOLS="$(mktemp -d)"
npm install --prefix "$GATEWAY7_OPENCODE_TOOLS" --no-audit --no-fund @opencode/cli@2.3.2
```

The package supplies `opencode2`; the managed smoke checks for `opencode v2.3.2` before starting PostgreSQL.
If you only want to verify the setup without using an account, skip to [the synthetic smoke](#verify-without-external-inference).
The optional live check below can spend provider tokens, including on failure or timeout; a model may choose not to call a tool.
Set `GATEWAY7_LOCAL_URL` to the printed loopback URL and `GATEWAY7_LOCAL_MODEL` to the same canonical ID as the managed allowlist.

```bash
export GATEWAY7_LOCAL_URL=http://127.0.0.1:PORT
export GATEWAY7_LOCAL_MODEL=gpt-4.1-mini
uv run --locked python - <<'PY'
from getpass import getpass
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

from scripts.smoke_opencode import ensure_no_ancestor_configs, isolated_environment, opencode_config

model = os.environ["GATEWAY7_LOCAL_MODEL"]
base = os.environ["GATEWAY7_LOCAL_URL"]
address = re.fullmatch(r"http://127\.0\.0\.1:([0-9]{1,5})", base)
if address is None or not 1 <= int(address[1]) <= 65535:
    raise SystemExit("Set GATEWAY7_LOCAL_URL to http://127.0.0.1:<port> with a port from 1 to 65535")
binary = Path(os.environ["GATEWAY7_OPENCODE_TOOLS"]).resolve() / "node_modules/.bin/opencode2"
with tempfile.TemporaryDirectory(prefix="gateway7-opencode-local-") as temporary:
    root = Path(temporary).resolve()
    project = root / "project"
    project.mkdir()
    ensure_no_ancestor_configs(project)
    fixture = project / "agent-fixture.txt"
    profile = opencode_config(base + "/v1", model, responses=True)
    (project / "opencode.json").write_text(json.dumps(profile), encoding="utf-8")
    fixture.write_text("GATEWAY7_AGENT_OK\n", encoding="utf-8")
    environment = isolated_environment(root, getpass("Gateway application token: "))
    subprocess.run(
        [str(binary), "--standalone", "run", "--model", profile["model"],
         "--agent", "gateway7-smoke", "--title", "Gateway7 managed file-read check",
         "Read agent-fixture.txt with the read tool and return its control string."],
        cwd=project, env=environment, stdin=subprocess.DEVNULL, timeout=60, check=True,
    )
PY
```

The client waits at most 60 seconds; that does not limit provider billing or undo requests already sent.
The generated profile denies all tools except `read` on the literal `agent-fixture.txt`, in both the global and smoke-agent rules.
OpenCode matches [paths inside the project](https://opencode.ai/v2/docs/permissions#actions) relative to the active directory.
The profile does not edit home configuration.
This is not a filesystem or network sandbox; the same trusted CLI, system configuration and ancestor directory requirements apply as in the [Chat smoke](#reproduce-the-harness-check-without-a-provider-account).

### Verify without external inference

From the checkout, run the opt-in smoke with the same pinned CLI installation:

```bash
uv run --locked python scripts/smoke_opencode.py --managed-responses \
  --opencode "$GATEWAY7_OPENCODE_TOOLS/node_modules/.bin/opencode2" \
  --model gpt-4.1-mini
```

The smoke starts only the existing Compose PostgreSQL service in its own disposable project, briefly publishes it on an ephemeral loopback port, and runs the production gateway and OpenAI adapter locally with injected fragmented upstream SSE.
It uses synthetic credentials and the managed YAML's required middleware, uses the same one-model allowlist for both the provider and application client, and checks that the key still works after a gateway restart.
It checks that a missing token gets 401, an unlisted model gets 403, an invalid request exactly 10 MiB reaches validation, and 10 MiB plus one byte gets 413 before provider work.
The fixture requires an actual native Responses ingress request over 64 KiB from the pinned CLI.
The CLI must complete one `read`, replay its full result with the original call ID, and receive the synthetic final answer.
The fixture exercises the supported function-call delta `obfuscation` padding and reports `cache_write_tokens_details` through the native response without changing token accounting.
In a second synthetic session, the CLI must deny `read` on a same-named file in a subdirectory and replay a permission error, not the file's contents.
The check asserts native streaming and the 1024-token cap at the upstream adapter, then removes only its own database project and volume.
Docker and npm may need network access to install the pinned image and CLI initially; inference stays synthetic and no live account or model behavior is verified.

### Stop or reset the local project

Use `gateway7_local_compose down` to stop the gateway and PostgreSQL without deleting managed clients, policy or usage.
To bring it back in a new shell, repeat only the fresh-shell commands under [Start the managed gateway](#start-the-managed-gateway).
Reuse the same project directory, database password and Fernet key, and check the published gateway address again.
For a deliberately disposable project only, use `gateway7_local_compose down --volumes` to remove its database data.
If you added the optional HTTPS override, include it for cleanup too.
After stopping the project, you can also remove its gateway image with `project_name="$(gateway7_local_project_name)" && docker image rm "$project_name:local"`.
Do not use a shared or live project name, remove unrelated volumes, or regenerate the Fernet key for a database that holds encrypted provider credentials.
When finished, close the dedicated server shell to clear its exported credentials.

## Real providers

### OpenAI with a `.env` file

From a new checkout, copy the template:

```sh
cp -n .env.example .env
chmod 600 .env
```

Open `.env` in your editor and fill in two values:

- `OPENAI_API_KEY`: your OpenAI API key.
- `GATEWAY7_CLIENT_TOKEN`: a different random token from your password manager, 16–512 visible ASCII characters without spaces.

The template already selects the live Compose files and `config/openai.yaml`.
Use single quotes around a `.env` value containing literal `$` or `#` characters.
If you already have `.env`, keep your secrets and copy the four presets from `.env.example`: `COMPOSE_FILE`, `COMPOSE_PATH_SEPARATOR`, `GATEWAY_CONFIG_FILE` and `GATEWAY_KEY_ENV`.
Stop any demo using port 8000, then run:

```sh
docker compose up --build --detach --wait
docker compose exec -T gateway gateway7 smoke --token-env GATEWAY7_CLIENT_TOKEN
```

No exports, Python installation or YAML edits are needed for the sample.
The second command reuses the container's gateway client token and sends at most one potentially billable chat request.
It reports status, safe request IDs and token usage without printing credentials or the model's answer.
Open Grafana at `http://127.0.0.1:3000/d/gateway7-overview`.
Use `docker compose logs --tail=50 gateway` to inspect safe logs and `docker compose down` to stop the stack.

Compose reads `.env` from this checkout: `COMPOSE_FILE` selects the base and live override, and `COMPOSE_PATH_SEPARATOR` fixes the file-list separator across platforms.
Values exported in your shell take precedence over `.env`; remove stale exports when switching configurations.
An explicit `-f compose.yaml` overrides that file selection and starts the synthetic demo.
The gateway itself reads process variables; Compose loads the file and passes only the selected provider key, client token and proxy variable into the container.
Keep `.env` private: Git ignores it, the image build excludes it and it is not mounted into the container.
Avoid printing the expanded live Compose config because it can contain credentials.

After editing `.env`, recreate the gateway to apply the values:

```sh
docker compose up --detach --wait --force-recreate gateway
docker compose exec -T gateway gateway7 smoke --token-env GATEWAY7_CLIENT_TOKEN
```

### Choose a provider and model

Select one provider for each running gateway.
The sample files already define a model, an authenticated client and the reference middleware chain.

| Config file | Model in the sample | Provider key variable |
| --- | --- | --- |
| `config/openai.yaml` | `gpt-4.1-mini` | `OPENAI_API_KEY` |
| `config/claude.yaml` | `claude-haiku-5-5` | `ANTHROPIC_API_KEY` |
| `config/gemini.yaml` | `gemini-3.8-flash` | `GEMINI_API_KEY` |

Your provider account must have access to the selected model.
`provider.model` is a default, not an allowlist; requested model IDs are not silently replaced.
When changing the default, keep it permitted by every explicit provider/client restriction; omitted allowlists do not need per-model edits.
See [model permissions](authentication.md#configure-clients) for omitted, empty and explicit restrictions, and the [authenticated catalog](api.md#model-catalog-and-permission-filtering) for bounded OpenAI discovery.
For Claude or Gemini with `.env`, change `GATEWAY_CONFIG_FILE` and `GATEWAY_KEY_ENV` to the matching file and variable, and add that provider key to the file.
Keep the same two Compose file selectors and the separate gateway client token.
For a network proxy or a custom outbound HTTP transport, see [provider transports](provider-transports.md).
Setting a proxy URL alone does not enable proxy routing.

### Select and validate a config

The `.env` example already selects OpenAI.
Validate the sample with a Python checkout:

```sh
uv run --locked gateway7 validate --config config/openai.yaml
```

Expect `Configuration valid: provider=openai; middleware=4` for the OpenAI sample.

With a built image, validate the selected Compose configuration without installing Python locally:

```sh
docker compose -f compose.yaml -f compose.live.yaml run --rm --no-deps \
  gateway validate --config /etc/gateway7/gateway.yaml
```

Validation needs no credentials and makes no provider call.
Gateway YAML is limited to 1 MiB of UTF-8 input, 10,000 distinct nodes and 64 nested levels.
Ordinary shared aliases are supported; recursive aliases, duplicate keys and non-string keys are rejected before configuration values are constructed.
It checks configuration and imports trusted plugin factories; those factories may have their own side effects.
A valid config does not prove that an account or model is available.

### Supply server credentials

Skip this section if you filled in `.env` above.
Use a secret manager or private environment injection in a shared deployment.
For local Python startup, keep an external private JSON file with string values for the credential names referenced by the selected YAML; this example contains placeholders only:

```json
{
  "OPENAI_API_KEY": "{{provider_api_key}}",
  "GATEWAY7_CLIENT_TOKEN": "{{gateway_client_token}}"
}
```

Create that file outside the repository with owner-only access; never commit it or put its values in command-line arguments.
After the one-time `uv sync --locked` installation and initial configuration, start the normal server with one command:

```sh
uv run --locked gateway7 serve --config config/openai.yaml --secrets-file PATH
```

Replace `PATH` with the explicitly selected external private JSON file; no file is discovered automatically or evaluated as shell code.
Existing environment variables win over file entries, including empty values; the entire selected file is still validated, even when its entries are shadowed.
Only configured provider-key, client-token, operator-token, PostgreSQL URL and explicitly selected built-in HTTP proxy variable names may appear; see the [file constraints](cli.md#run-a-configured-server).
Supplying a proxy variable through this file still requires the explicit [HTTP proxy transport module and `settings.url_env`](provider-transports.md#configure-the-built-in-proxy); setting `HTTP_PROXY` alone does not enable routing.
To keep using an environment-only local Bash session, the prompts below read values without echoing them or putting them in shell history.
Create a separate random client token in your password manager: 16–512 visible ASCII characters, without spaces.
Select OpenAI as shown, or use the matching config and key variable from the provider table:

```sh
export GATEWAY_CONFIG_FILE=./config/openai.yaml
export GATEWAY_KEY_ENV=OPENAI_API_KEY
read -r -s -p 'Provider API key: ' "$GATEWAY_KEY_ENV"
printf '\n'
export "$GATEWAY_KEY_ENV"
read -r -s -p 'Gateway client token: ' GATEWAY7_CLIENT_TOKEN
printf '\n'
export GATEWAY7_CLIENT_TOKEN
```

The client token must differ from the provider key.
Keep credential values out of YAML and committed files.
The gateway does not parse `.env`; Compose loads it for the Docker flow above.
Avoid printing the expanded live Compose config because it can contain injected credentials.

### Start the server and send a request

For the `.env` Compose flow, use the commands above.
The private-file command above already starts the Python server; the alternatives below retain the existing environment-only and Compose flows.
For a process-environment setup, stop the demo first if it uses port 8000.
Choose one launch method:

```sh
# Python: keep this terminal open.
uv run --locked gateway7 serve --config "$GATEWAY_CONFIG_FILE"
```

```sh
# Docker: start the live gateway and monitoring stack.
docker compose -f compose.yaml -f compose.live.yaml up --build --detach --wait
```

The live override mounts the selected YAML read-only and passes the selected provider key and `GATEWAY7_CLIENT_TOKEN` to the server.
`GATEWAY_KEY_ENV` must match the YAML `provider.key_env`.
For an explicit proxy transport, it also forwards `GATEWAY7_PROXY_URL`; see the [proxy configuration](provider-transports.md#configure-the-built-in-proxy) before starting the stack.
The live stack does not start the synthetic provider.

In a client terminal, enter the installed Python checkout and paste the same gateway client token:

```sh
read -r -s -p 'Gateway client token: ' GATEWAY7_TOKEN
printf '\n'
export GATEWAY7_TOKEN
uv run --locked gateway7 smoke --model gpt-4.1-mini --max-tokens 256
```

Use the selected model ID if you changed the OpenAI sample or chose another provider.
`smoke` checks liveness, local readiness and authenticated model access, then sends at most one short chat request without retries.
With a real provider configured, this can consume paid tokens, including when the final check fails.
Its JSON report includes `passed`, individual `checks`, `chat_attempts`, duration, safe request IDs and reported token usage; it omits the answer and credentials.
Exit 0 means the checks passed; any other exit needs investigation before the demonstration.
The [CLI reference](cli.md#check-a-running-gateway) covers options and failure reporting.

Confirm the selected server configuration yourself: smoke cannot distinguish a real provider from a synthetic server by its response alone.
`/ready` alone confirms initialization, not OpenAI account, model or proxy access.
Use [the API guide](api.md) to connect an application without the Gateway7 CLI.
See [authentication](authentication.md) for additional clients, model access and token rotation.

For a live Compose stack, keep both config arguments when reading logs or stopping it:

```sh
docker compose -f compose.yaml -f compose.live.yaml logs --tail=50 gateway
docker compose -f compose.yaml -f compose.live.yaml down
```

The samples allow 60 seconds for a whole request and 30 seconds for provider transport operations.
Before response headers are sent, provider failures return a safe HTTP 502 and the gateway's overall deadline returns HTTP 504.
Opt-in early delivery can instead fail after HTTP 200 has started; see [early-text error handling](api.md#opt-in-to-early-chat-completions-text).
Some models can use tokens without producing a supported final answer, especially with a small output budget.
Missing or invalid usage is returned as `null`.
Use the [provider failure reasons](observability.md#provider-failure-reasons) to diagnose errors.

### Choose streaming delivery mode

Buffered delivery remains the default for `POST /v1/chat/completions` with `stream: true`; omitting `X-Gateway7-Stream-Mode` or setting it to `buffered` retains full-response checks.
The implemented `X-Gateway7-Stream-Mode: early` path is under independent review and requires a separately reviewed request-only configuration, not merely a client header change.
Every active middleware must explicitly support its early request hook, and the reference middleware require `phase: request`; a missing hook returns HTTP 400 before provider work.
With hooks present, a reached `phase: response` or `phase: both` hook refuses early mode with HTTP 400 unless an earlier request hook has already denied with HTTP 403 (`policy_denied`); neither outcome invokes the provider.
The convenient `config/openai.yaml` includes `phase: both` phone/email masking and response redaction: an otherwise allowed early request returns HTTP 400, while `BLOCK-ME-TEST` is denied first by its request guard with HTTP 403 (`policy_denied`).
Both paths make zero provider calls.
Keep that protected sample unchanged for normal use; do not remove required policies or weaken privacy across shared clients to obtain earlier text.
If response blocking, masking, redaction or returned-tool-argument inspection is required, use buffered mode rather than early delivery.

For a deliberate request-only deployment, review its policy boundary separately, keep provider keys server-side, validate the configuration and restart as described above.
Configuration validation does not prove early compatibility or provider access.
Clients must handle a late SSE error or aborted HTTP 200 stream without treating an already received prefix as successful completion; tool calls still wait for complete validation.
The [API contract](api.md#opt-in-to-early-chat-completions-text) describes selection, rejection, backpressure and error behavior.
This Chat mode does not establish early OpenCode integration or a full Codex profile; the separate native HTTP subset is described below.

### Native Responses setup boundary

The OpenAI configuration also serves the [native `/v1/responses` HTTP subset](api.md#native-responses-http) as JSON or default checked native SSE, with the same gateway token, model allowlist and server-held provider key.
The shipped reference email, phone and content-policy middleware implement native request preparation and reverse response checking; keep their configured privacy phases rather than removing policies for a client.
A company plugin needs the separate [native API v2 hooks](plugins.md#native-responses-hooks); a valid Chat-only plugin or passing generated Chat fixtures does not make it compatible.
Missing native hooks, unsupported fields and unconsented opaque/hosted requests reject before provider work.
The native default is 1024 output tokens, explicitly bounded to 1–4096, and the [request-body limit](#configuration-and-http-contract) includes history, metadata and inline media.

Consent is per request: `X-Gateway7-Allow-Opaque` and `X-Gateway7-Allow-Hosted-Tools` are separate, default-denied headers with exact `true`/`false` values, not YAML settings or provider keys.
Review the [inspection and execution limitations](api.md#explicit-opaque-and-hosted-tool-consent) before enabling either: opaque bytes are not inspected, and hosted search can execute before response policy sees a result.
Consent does not replace plaintext policy checks or weaken another client's configuration.

The implemented [native early-text contract](api.md#opt-in-to-native-early-text) requires `X-Gateway7-Stream-Mode: early`, `stream: true`, OpenAI and compatible request-only native hooks; the two independent consent headers remain unchanged.
The protected sample is not early-compatible: a reached response-dependent hook refuses with HTTP 400 unless an earlier request guard has already denied with HTTP 403, with zero provider calls in either case.
Only the uninterrupted assistant message/output-text part at output/content indices `0/0` is eligible for an early prefix; supported complex profiles can hold text until final validation without losing native order or identity.
The same backpressure, admission, deadlines and owned-job cleanup apply; no all-profile first-token or throughput improvement is promised.
The app/parser/encoder/pipeline seams have landed, but production typed-provider integration and end-to-end early acceptance remain separate; no gateway/container, live or paid early verification is claimed.
The existing native default HTTP checks are synthetic evidence, not proof of real Codex or provider-account readiness.
No Codex installation command or version-specific runner profile is prescribed here until actual gateway/container harness evidence is available.
For an optional billable plaintext check, use the bounded API example and monitor your own per-run request/token and spending budget; no consent grants or run-wide billing cap are implied.

### Rehearse the live demonstration

With the unchanged OpenAI `.env` Compose stack, show the contact-handling case and the request policy:

```sh
docker compose exec -T gateway gateway7 chat --token-env GATEWAY7_CLIENT_TOKEN \
  --message 'Draft a short support reply for synthetic@example.com, phone +7 999 123-45-67.' \
  --max-tokens 256
docker compose exec -T gateway gateway7 chat --token-env GATEWAY7_CLIENT_TOKEN \
  --message 'BLOCK-ME-TEST' --max-tokens 256
```

The first command makes another potentially billable call; its wording can vary.
The second must report HTTP 403 and exit 1 without a provider call because the sample's request guard blocks that exact marker.
Check the configured rule before using it on a modified deployment; otherwise it may reach the provider.
Show [Grafana](observability.md#what-the-dashboard-shows) and correlate the request ID from the smoke report with safe gateway logs.

Prove masking and response redaction with the [deterministic regression fixtures](middleware-catalog.md#ordering-and-verification) before the meeting.
An email missing from a model's answer does not prove it was masked before sending; a model also need not repeat the response-redaction marker.
Use synthetic contacts and keep prompt bodies out of logs.

Record the tested commit with `git rev-parse HEAD` and keep its image and configuration available.
After changing credentials or YAML, recreate the gateway and run smoke again as shown in the [`.env` recipe](#openai-with-a-env-file).
Each smoke invocation can make one paid call.
If the new configuration fails, restore the saved image/configuration and recreate it before rechecking.
Use the [architecture](architecture/README.md#customer-view), [middleware authoring](authoring.md) and this live recipe as the short documentation route during the demonstration.

## Configuration and HTTP contract

| Setting | What it controls |
| --- | --- |
| `provider.kind` | `fake`, `openai`, `claude` or `gemini` |
| `provider.base_url` | Official HTTPS origin for a real provider; literal loopback HTTP for a fake provider |
| `provider.key_env` | Name of the server environment variable holding the provider key |
| `provider.model` | Default model; using it must pass the effective provider/client restrictions |
| `provider.allowed_models` | Optional provider-wide model restriction; omission is unrestricted, `[]` denies all |
| `provider.timeout_seconds` | Provider transport timeout; default 30 seconds |
| `limits.request_timeout_seconds` | Whole-request deadline; default 10 seconds, 60 in the real-provider samples |
| `limits.hook_timeout_seconds` | A middleware's combined request/response work budget; default 2 seconds, excluding waits for the next handler |
| `limits.max_body_bytes` | Request body limit; default 10 MiB (10,485,760 bytes), with lower YAML overrides supported |
| `limits.max_concurrent_requests` | Active pipelines per process; default 64, configurable from 1 to 10,000 |
| `auth` | Client token environment names and optional per-client model restrictions, intersected with the provider restriction |
| `auth.operator_token_env` | Optional separate operator credential environment name; enables the console and protected usage reads |
| `auth.management_database_url_env` | Environment variable naming a PostgreSQL DSN; primary durable management backend, with one gateway process per database |
| `auth.management_db` | Optional private SQLite path for explicit local management; mutually exclusive with the PostgreSQL selector |
| `auth.session_cookie_secure` | Secure operator-session cookie by default; disabling is accepted only for explicit direct loopback HTTP development |
| `auth.session_ttl_seconds` | Absolute ordinary operator-session lifetime, default 43,200 seconds; range 60–604,800 |
| `auth.session_remember_ttl_seconds` | Remembered-session lifetime, default 604,800 seconds; range 60–604,800 |
| `auth.clients.<name>.limits.max_concurrent_requests` | Optional client request capacity, including delivery and cleanup; integer 1–10,000, absent/null means no additional client limit |
| `auth.clients.<name>.limits.requests_per_minute` | Optional per-client token-bucket request rate; integer 1–1,000,000, absent/null means unlimited |
| `plugins` | Named middleware instances and their validated settings |
| `middleware` | Request order; buffered responses pass through the chain in reverse; early mode requires explicit request-only compatibility |

Unknown fields, invalid settings and missing required middleware stop startup.
`serve` also loads credentials and runs plugin startup hooks before becoming ready.
Changing installed middleware code or startup YAML settings, the recovery operator credential, session-cookie settings or the control encryption key requires a server-side deployment and restart.
In managed mode, the provider panel validates and publishes live provider settings; admitted requests drain through their existing adapter.
Enable [managed administration](authentication.md#manage-users-in-the-operator-console) to create password operators and application users, change client permissions and limits, and build or assign supported managed policies without restarting.
Follow the [first-sign-in walkthrough](admin-controls.md#first-sign-in) and retain HTTPS for shared browser sessions.
Configuration-only clients retain the YAML/environment and restart workflow.

Each app instance (worker) permits up to 64 MiB of buffered ingress payloads, including overlapping copies during body replay: 44 MiB for authenticated traffic and 20 MiB for public routes and deployments with client authentication disabled.
If a body is known to exceed its request cap, Gateway7 returns HTTP 413; it can return HTTP 503 `overloaded` sooner if it runs out of buffer capacity before that overflow is known.
This is not a limit on process RSS or decoded request memory.
Independent limits such as operator request bodies and upstream responses and SSE events are unchanged.

Pipeline capacity is separate and checked after authentication and payload/model validation, just before middleware starts.
When all slots are busy, a new chat request gets HTTP 503 with code `overloaded`; it is not queued and makes no provider call.
The slot stays busy until the pipeline task finishes, including cancellation cleanup.
Health, metrics and model-list requests do not use these slots.
Each process has its own limit; this setting is not a per-client quota or a limit on connections and body reads.
Optional [client request limits](authentication.md#limit-concurrent-client-requests) add isolated per-client capacity without changing this global pipeline count.

Timeouts depend on cooperative async code.
A plugin that blocks Python or ignores cancellation can keep running and hold its slot.
Plugins are trusted Python code in the gateway process, not isolated services or sandboxed code.

The [HTTP API reference](api.md) covers native chat, the supported OpenAI-compatible subset and error bodies.
`/health` reports process liveness; `/ready` reports local startup/shutdown state without calling a provider.
`/metrics` exposes Prometheus text.
Real-provider traffic uses the official HTTPS origins with server-held keys in headers; custom origins and redirects are not used.
Proxy routing is an explicit [provider transport](provider-transports.md) setting; implicit HTTP proxy and certificate environment settings are ignored.
Gateway7 does not retry, route between providers or fail over automatically.

## Checks and tests

From an installed development checkout:

```sh
uv run --locked ruff format --check gateway7
uv run --locked ruff check gateway7
uv run --locked mypy gateway7
uv run --locked pytest -q
uv run --locked python -m demo.run
uv build --wheel
```

With the default Compose demo running, check the complete local stack:

```sh
python scripts/smoke_compose.py
```

The smoke checks both chat APIs, client/model access, policy behavior, metrics, Prometheus and Grafana.
The Python CI workflow also checks a normally installed wheel and generated plugin outside the checkout, then builds and tests the Compose stack on Ubuntu.
These synthetic checks do not verify real-provider account access or replace a test on another operating system.
See [CONTRIBUTING.md](https://github.com/iteam7/gateway7/blob/main/CONTRIBUTING.md#checks-and-documentation) for documentation checks and contributor workflow.
