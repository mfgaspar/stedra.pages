# Install Stedra

Stedra runs on your computer, beside your code. It drives a coding agent you already use, and you follow along in a terminal or in the app.

```mermaid
flowchart LR
  You["You"] --> Terminal["Terminal"]
  You --> App["Stedra app"]
  Terminal --> Stedra["Stedra"]
  App --> Stedra
  Stedra --> Agent["Your coding agent"]
  Agent --> Code["Your Git repository"]
```

**Does your team already run a Stedra server?** Then you only need [the app](#use-the-app), from a [downloaded copy of Stedra](#1-install), and the server's address.

## Before you start

You need [Git](https://git-scm.com/downloads) and an account with one coding agent: Claude Code, GitHub Copilot, Cursor, OpenAI Codex or Google Antigravity. To use the app, you also need [Node.js](https://nodejs.org/).

<!-- docs-os:windows -->

On Windows, use [Git for Windows](https://git-scm.com/download/win). Stedra runs some steps with the shell that comes with it.

<!-- /docs-os -->

## 1. Install

Download Stedra and run its installer. It asks before adding anything it needs.

<!-- docs-os:macos,linux -->

On macOS and Linux:

```bash
git clone https://github.com/mfgaspar/stedra.git
cd stedra
./install.sh
```

<!-- /docs-os -->

<!-- docs-os:windows -->

On Windows, in PowerShell:

```powershell
git clone https://github.com/mfgaspar/stedra.git
cd stedra
.\install.ps1
```

<!-- /docs-os -->

You now have the `sted` command. If your terminal can't find it, run `uv tool update-shell` and open a new terminal.

## 2. Sign in to your coding agent

Install your agent's command-line tool if you don't have it, then sign in once:

| Agent | Sign in with |
|---|---|
| Claude Code | `claude auth login` |
| GitHub Copilot | `copilot login` |
| Cursor | `cursor-agent login` |
| OpenAI Codex | `codex login` |
| Google Antigravity | `agy login` |

Have more than one? Stedra uses the first that is ready, in this order. You can [choose another](coding-agents.md).

## 3. Check that it works

```bash
sted check
```

It looks for Git and your agent, and tells you how to fix anything missing. When it passes, you are ready for [your first build](first-build.md).

## Use the app

Prefer the terminal? Skip this. The app shows the same work on a screen, and it needs Stedra's server running first.

### Start the server

```bash
sted serve
```

Leave it running. If your team already has a server, skip this step.

### Get the app

In a second terminal, go to the `stedra` folder you downloaded and build the desktop app:

```bash
cd app
npm install
npm run desktop:dist
```

Then install it from `app/release/`.

### Connect the app to the server

Open the app and add `http://127.0.0.1:8765` on **Connect**. For a team server, use its address and sign in when asked.

## Update later

In the `stedra` folder, run `git pull`, then the installer again. Your projects and run history stay.
