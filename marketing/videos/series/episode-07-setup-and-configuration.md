# Episode 7 — How Do I Set Up Stedra and Connect a Coding Agent?

**Target runtime:** 4:45–5:30 (about 640 spoken words at a measured 125–135 words per minute)  
**Format:** Screen-led, voiceover-led, 16:9  
**Search question / intent:** After understanding the operating model, how do I configure a coding agent and project to get started?  
**Evidence status:** The audience research note records “ai software factory setup” and “ai coding agent setup” as YouTube autocomplete suggestions. These support a directional setup/tutorial topic only; they are not search-volume figures, popularity rankings, or representative demand.

## Learning outcome

Viewers will understand the order of setup decisions: choose where the agent runs and authenticates, confirm the Stedra server and project, select a project default agent and compatible workflows, and check prerequisites before starting work. They will know that setup enables a workflow but does not guarantee correct output.

## Cross-role relevance

- **Developers:** confirm the coding-agent executable/authentication environment and project prerequisites.
- **Project managers:** understand which server, project, and workflow defaults must be ready before a team starts.
- **Vibe coders:** follow a bounded setup path and know when to ask an administrator for server-side access rather than pasting credentials into a project.

## Narration

### 0:00–0:55 — Put setup last, on purpose

Setup is easier to understand once you know what you are setting up for. In the earlier lessons, we followed work from intent to a human start decision, read status, and separated execution evidence from actual verification. Now we can connect an agent and prepare a project without treating configuration as the goal by itself.

This lesson is an orientation, not an exhaustive settings tour. The CSV-export request remains a hypothetical example; it was not verified as a real demo item. Local seeded UI, if shown, must be labeled demo or illustrative.

### 0:55–1:50 — Identify where the agent runs

Stedra calls a coding agent an engine. First decide whether work runs through a local CLI or through a Stedra server used by the web or desktop app. The place that runs the work is also where its agent needs to be available and authenticated.

The coding-agent guide lists Claude Code, GitHub Copilot, Cursor, OpenAI Codex, and Google Antigravity, along with their setup checks. The exact installation and sign-in steps differ. For a deployed server, an administrator manages the server-side agent and secrets. If you do not manage that server, ask its administrator to enable the agent rather than copying a token into a work item.

### 1:50–2:45 — Connect to the right server and project

In the app, confirm the selected server and sign in if needed. A missing project can mean the wrong server is selected or the project is not registered or visible to your account. Troubleshooting starts with checking the server URL and access, not reinstalling an agent at random.

For an existing project, choose its settings and select the default engine. That default applies when a work item uses auto; an individual item can choose a different available engine. Availability still depends on the server being able to run and authenticate it. Signing in to an account in your browser does not necessarily sign in the CLI or server-side agent.

### 2:45–3:35 — Keep project configuration focused

The project also has Feature and Bug workflow defaults. Choose the compatible configured workflow for the kind of work; do not change or author workflows as part of this setup lesson. Project settings may also include a test command and tools that a workflow expects. If a run cannot start, read the start error or reason before retrying.

The New work item drafting chat has an additional requirement: Claude Code or GitHub Copilot must be the server’s default engine. A project-level default alone does not enable that chat. This is one reason to check the documented prerequisites instead of assuming that choosing an agent in one place configures every feature.

### 3:35–4:25 — Verify before starting

Use the documented setup check for the selected agent. For CLI builds, the coding-agent guide recommends `sted check` or an engine-specific check. One documented caveat: the Copilot check does not verify sign-in, so a small test run is needed to check authentication. Treat that as a controlled test, not as proof that feature output is correct.

For the hypothetical CSV export, setup only answers whether the selected project and agent are in place to attempt work. It does not confirm that the request is clear, that all requirements are met, or that output is safe to ship. Those remain people’s decisions and checks.

### 4:25–5:20 — Bring the roles together, then apply the loop

A developer can verify the execution environment and project test prerequisites. A project manager can confirm that the right project and Feature or Bug path are available to the team. A vibe coder can check access and agent selection, then ask an administrator for missing server setup without handling secrets directly.

Once your environment is ready, open the Stedra getting-started guide linked in the description. Begin with one small feature or bug: clarify its outcome, choose whether to start it, then inspect the change and verify it with your project’s real checks. That is a practical first step into the work loop.

## Timestamped storyboard and capture notes

| Time | Screen-led visual and on-screen text | Capture notes |
| --- | --- | --- |
| 0:00–0:55 | Recap sequence: **Intent → human choice → status → inspection → setup**. Show the CSV request only on a **HYPOTHETICAL / ILLUSTRATIVE** card. | Do not imply the request was a live demo item. Keep setup framed as last in the learning sequence. |
| 0:55–1:50 | Diagram two execution locations: **local CLI** and **Stedra server**; show a generic agent selector with supported agent names as text. | Do not imply integrations are authenticated or tested in the local demo. Keep secrets out of frame. |
| 1:50–2:45 | Show server switcher and Project settings only if verified; annotate **right server · project access · default engine · per-item override**. | Mark seeded UI **DEMO / ILLUSTRATIVE**. Do not show credentials, account identifiers, tokens, or personal data. |
| 2:45–3:35 | Feature/Bug workflow defaults and test command/tool settings as a schematic. On-screen note: **Use configured workflows; authoring is out of scope.** | Do not teach workflow creation, YAML, hooks, or tuning. Show exact controls only after verifying current screen labels. |
| 3:35–4:25 | Show documentation/check command as text, plus **check prerequisites ≠ verify feature correctness**. | Do not run commands or start a real workflow as part of capture. Distinguish Copilot sign-in caveat accurately. |
| 4:25–5:20 | Role callouts; end card: **Getting started guide · Begin with one small feature or bug**. | Point to the getting-started guide in the description; verify its route before publishing. Keep the URL out of narration. |

## First-party sources

- [Coding-agent setup](https://mfgaspar.github.io/stedra/docs/coding-agents/)
- [Stedra app guide](https://mfgaspar.github.io/stedra/docs/app/)
- [Troubleshooting](https://mfgaspar.github.io/stedra/docs/troubleshooting/)
- [How Stedra works](https://mfgaspar.github.io/stedra/docs/software-factory/)
- [Approved series map and episode evidence](README.md)
- [AI Software Factory audience research](../../research/ai-software-factory-audience-research.md)

## Next-step CTA

**Next step:** Open the Stedra getting-started guide linked in the description and begin with one small feature or bug.

## Production notes (not for narration)

- The app guide is the suggested series-wide getting-started destination, and the coding-agent guide supports this setup lesson. Verify the getting-started guide route and its suitability before publishing or adding a URL to metadata; do not speak a pending verification instruction.
- The readiness report confirms only the local demo overview and API data, not an authenticated provider setup or end-to-end agent run. Do not portray the demo as proof of a real integration.
- Keep local seeded UI labeled **DEMO / ILLUSTRATIVE** and avoid exposing secrets or private setup details.
