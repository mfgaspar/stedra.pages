# Configure your coding agent

Pick an agent below and sign in where the work runs: on your machine for the CLI, or on the Stedra server for the web and desktop apps. Stedra calls the coding agent an **engine**.

```mermaid
flowchart LR
  Install["Install the agent"] --> Sign["Sign in<br/>where work runs"]
  Sign --> Check["sted check"]
  Check --> App["Choose it in the app"]
  Check --> Cli["Set the CLI default"]
```

After sign-in, [choose the agent in the app](#choose-an-agent-in-the-app) or [set the CLI default](#set-the-default-for-cli-builds).

| Coding agent | Engine ID | Executable |
| --- | --- | --- |
| [Claude Code](#claude-code) | `claude` | `claude` |
| [GitHub Copilot](#github-copilot) | `copilot` | `copilot` |
| [Cursor](#cursor) | `cursor` | `cursor-agent` (or `agent`) |
| [OpenAI Codex](#openai-codex) | `codex` | `codex` |
| [Google Antigravity](#google-antigravity) | `antigravity` | `agy` |

## Claude Code

Use the `claude` executable on your `PATH`, or the copy bundled with the Claude Agent SDK. Run `claude auth login` or provide `ANTHROPIC_API_KEY` in the runtime environment.

Check the setup with `sted check --engine claude`. When you have not configured an engine, Stedra tries Claude Code first.

## GitHub Copilot

Install **Copilot CLI** so `copilot` is on your `PATH`. Run `copilot login`, or provide `COPILOT_GITHUB_TOKEN` in the CLI runtime environment. Signing in to GitHub in your browser or editor does not sign in the Copilot CLI.

Check the setup with `sted check --engine copilot`. For a deployed server, see the [server secrets reference](deploy.md#secrets-each-server-needs) for `GH_TOKEN`.

## Cursor

Install **Cursor CLI** so `cursor-agent` (also known as `agent`) is on your `PATH`. Run `cursor-agent login` or provide `CURSOR_API_KEY` in the runtime environment.

Check the setup with `sted check --engine cursor`.

## OpenAI Codex

Install **Codex CLI** so `codex` is on your `PATH`. Run `codex login` or provide `CODEX_API_KEY` in the runtime environment.

Check the setup with `sted check --engine codex`.

## Google Antigravity

Install the Antigravity CLI so `agy` is on your `PATH`, then run `agy login`. If you deploy the server with a Gemini API key instead, set `GEMINI_API_KEY` and also configure `engines.antigravity.model_provider: gemini` as described in the [server secrets reference](deploy.md#secrets-each-server-needs).

Check the setup with `sted check --engine antigravity`.

## Choose an agent in the app

1. Make sure the Stedra server can run and authenticate the agent. If you do not manage that server, ask its administrator to enable the agent.
2. In your project, open **Manage → Project settings**. Set **Default engine** and save. This applies when a work item uses **auto**.
3. If you want a different agent for one work item, select it in that item's **Engine** field.

All five agents can run workflows. The **New work item** drafting chat requires Claude Code or GitHub Copilot as the *server's* default engine; the project default alone does not enable it. See the [app guide](app.md#servers-and-sign-in) and the [server deployment guide](deploy.md).

## Set the default for CLI builds

[Install `sted`](../README.md#install), then open the config file listed at the top of the [CLI configuration reference](cli.md#configuration). Set `defaults.engine` to the engine ID from the table. For example, to use GitHub Copilot:

```yaml
defaults:
  engine: copilot
```

If the file already has a `defaults` block, add `engine` to it rather than creating a second block. In your project, run `sted check` to verify the configured default. Copilot's check does not verify sign-in; use a small test run to check it. An `engine` set on a workflow or step can override the default; see [workflow engine options](workflow-reference.md#engines-and-models).

Keep tokens and API keys out of workflow YAML and Git. For a deployed server, configure credentials through its [secret settings](deploy.md#secrets-each-server-needs).
