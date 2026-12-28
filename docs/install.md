# Install Stedra

The **Server** package includes the `sted` CLI and serves the web app. Download it, set up a coding agent, start the server, and open the web app in your browser. You do not need to clone the repository or install the Desktop app.

```mermaid
flowchart LR
  Download["Download Server"] --> Agent["Set up coding agent"]
  Agent --> Server["Run sted serve"]
  Server --> Browser["Open web app"]
  Server --> CodingAgent["Your coding agent"]
  CodingAgent --> Repository["Your Git repository"]
```

## Before you start

You need [Git](https://git-scm.com/downloads) and an account with one coding agent: Claude Code, GitHub Copilot, Cursor, OpenAI Codex or Google Antigravity.

<!-- docs-os:windows -->

On Windows, install [Git for Windows](https://git-scm.com/download/win). Stedra uses the shell that comes with it.

<!-- /docs-os -->

## 1. Download Stedra

Download the **Server** archive for your operating system and processor from [Stedra Releases](https://github.com/mfgaspar/stedra/releases). The separate **Desktop** installer is optional and does not include the CLI or server.

Extract the archive. Keep the `_internal` folder beside the executable inside the extracted `sted` folder.

## 2. Set up a coding agent

Install your agent's command-line tool if you don't have it, then sign in:

| Agent | Sign in with |
|---|---|
| Claude Code | `claude auth login` |
| GitHub Copilot | `copilot login` |
| Cursor | `cursor-agent login` |
| OpenAI Codex | `codex login` |
| Google Antigravity | `agy login` |

Have more than one? Stedra uses the first that is ready, in this order. You can [choose another](coding-agents.md).

## 3. Start Stedra and open the web app

Open a terminal in the extracted `sted` folder and run:

The Windows release is not code-signed, and the macOS release is not signed or notarized yet. Start the server from a terminal with the command below instead of opening the executable directly.

<!-- docs-os:macos,linux -->

```bash
./sted serve
```

<!-- /docs-os -->

<!-- docs-os:windows -->

In Windows PowerShell:

```powershell
.\sted.exe serve
```

<!-- /docs-os -->

Leave the server running, then open [http://127.0.0.1:8765](http://127.0.0.1:8765) in your browser. Add a project from the web app to get started.

## Get the Desktop app

The Desktop app is optional. If you prefer a separate app window, download its installer for your operating system from [Stedra Releases](https://github.com/mfgaspar/stedra/releases). Open it and connect to `http://127.0.0.1:8765`, or use your team's server address.

## Update later

Download and extract the newer **Server** archive from [Stedra Releases](https://github.com/mfgaspar/stedra/releases), keeping `_internal` beside the executable. If you use the Desktop app, download its newer installer separately.

## Advanced: install from a source checkout

Use this if you need to install from a local checkout or Git URL instead of a packaged release.

<!-- docs-os:macos,linux -->

```bash
git clone https://github.com/mfgaspar/stedra.git
cd stedra
./install.sh
```

<!-- /docs-os -->

<!-- docs-os:windows -->

In PowerShell:

```powershell
git clone https://github.com/mfgaspar/stedra.git
cd stedra
.\install.ps1
```

<!-- /docs-os -->

To build the Desktop app from source, install [Node.js](https://nodejs.org/), then from the checkout run:

```bash
cd app
npm install
npm run desktop:dist
```

Install the built app from `app/release/`.
