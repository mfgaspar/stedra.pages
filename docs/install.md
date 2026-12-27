# Install Stedra

Stedra runs on your computer, beside your code. The **Server** download includes the `sted` CLI and serves the web app. The **Desktop** download is a separate, optional client. You do not need to clone the repository to install either one.

```mermaid
flowchart LR
  You["You"] --> Terminal["Terminal"]
  Terminal --> Server["Stedra server<br/>and CLI"]
  You --> Browser["Web app"]
  You --> Desktop["Desktop app<br/>(optional)"]
  Browser --> Server
  Desktop --> Server
  Server --> Agent["Your coding agent"]
  Agent --> Code["Your Git repository"]
```

**Does your team already run a Stedra server?** Skip to [get the Desktop app](#get-the-desktop-app) or open the server's web address in your browser.

## Before you start

You need [Git](https://git-scm.com/downloads) and an account with one coding agent: Claude Code, GitHub Copilot, Cursor, OpenAI Codex or Google Antigravity. The release packages include the runtime; you do not need to install Python or Node.js.

<!-- docs-os:windows -->

On Windows, use [Git for Windows](https://git-scm.com/download/win). Stedra runs some steps with the shell that comes with it.

<!-- /docs-os -->

## 1. Download the CLI and server

Open [Stedra Releases](https://github.com/mfgaspar/stedra/releases) and download the **Server** archive for your operating system and processor. The Server archive includes the full `sted` CLI and the server that serves the web app. The Desktop installer does not include the CLI or server.

The current [v0.1.1 release](https://github.com/mfgaspar/stedra/releases/tag/v0.1.1) is marked as a pre-release. Check the release notes for platform-specific notices before installing.

Extract the archive. Keep the `_internal` folder beside the executable inside the extracted `sted` folder.

<!-- docs-os:macos,linux -->

Open a terminal in the extracted `sted` folder:

```bash
./sted --help
```

<!-- /docs-os -->

<!-- docs-os:windows -->

On Windows, open PowerShell in the extracted `sted` folder:

```powershell
.\sted.exe --help
```

<!-- /docs-os -->

To use `sted` from any project folder, add the extracted `sted` folder to your `PATH` and open a new terminal. Otherwise, run the executable from its folder.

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

## 3. Check the setup

From the extracted `sted` folder, run:

<!-- docs-os:macos,linux -->

```bash
./sted check
```

<!-- /docs-os -->

<!-- docs-os:windows -->

```powershell
.\sted.exe check
```

<!-- /docs-os -->

It looks for Git and your agent, and tells you how to fix anything missing. When it passes, you are ready for [your first build](first-build.md).

## Use the web app

Start the server from the extracted `sted` folder:

<!-- docs-os:macos,linux -->

```bash
./sted serve
```

<!-- /docs-os -->

<!-- docs-os:windows -->

```powershell
.\sted.exe serve
```

<!-- /docs-os -->

Leave the server running, then open [http://127.0.0.1:8765](http://127.0.0.1:8765) in your browser. On the same computer, the Desktop app can connect to this address too.

## Get the Desktop app

If you prefer a separate app window, download the **Desktop** installer for your operating system from [Stedra Releases](https://github.com/mfgaspar/stedra/releases). It is a client: connect it to the server you started above, or to your team's server address. It does not install the `sted` CLI.

## Update later

Download and extract the newer **Server** archive from [Stedra Releases](https://github.com/mfgaspar/stedra/releases), keeping `_internal` beside the executable. If you installed the Desktop app, download its newer installer separately.

## Advanced: install from a source checkout

Use this route if you need to install from a local checkout or a Git URL instead of a packaged release. It requires cloning the repository.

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

The installer checks for Git, offers to install `uv` if needed, installs the CLI from the checkout, and runs `sted check`. To build the Desktop app from source, install [Node.js](https://nodejs.org/), then from the checkout run:

```bash
cd app
npm install
npm run desktop:dist
```

Install the built app from `app/release/`.
