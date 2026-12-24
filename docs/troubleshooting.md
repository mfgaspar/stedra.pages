# Troubleshooting

Start from what you see:

```mermaid
flowchart TB
  See{"What happened?"} --> A["Command or agent not found"]
  See --> B["App can't connect"]
  See --> C["Work won't start"]
  See --> D["Run stopped"]
  See --> E["Work finished, but it isn't on main"]
  A --> A1["Run sted check"]
  B --> B1["Check the server URL and sign-in"]
  C --> C1["Read the start error on the work item"]
  D --> D1["Answer the gate, or read the failed step"]
  E --> E1["Look for a pull request or branch"]
```

## sted or the coding agent is not found

Run `sted check` in the project checkout.

- **`sted` itself is missing:** follow the [installation guide](../README.md#install), and make sure the directory where `uv` installs tools is on your `PATH`.
- **The agent is missing:** check its executable and sign-in in [coding agent setup](coding-agents.md).

## The app cannot connect or a project is missing

1. Check that the Stedra server is running, and confirm its URL in the app's server switcher.
2. Sign in again if the session has expired.
3. If only a project is missing, make sure you selected the right server and that the project is registered on it.

See [servers and sign-in](app.md#servers-and-sign-in).

## A work item will not start

Open the work item and read its start error or reason first.

| What you see | What to do |
| --- | --- |
| It stays queued | The server is at capacity. Wait for a run to finish, or ask an Admin to raise the limit. |
| It asks for a test command | Set one in the project's settings. |
| The button is disabled | Hover over it or focus it to see which role you need. |
| You are on a phone | Use a wider window to create or edit work. |

## A run is paused or failed

Open the work item's latest run.

- **Paused:** it is waiting for a decision or an answer. Read the step and its evidence before you act.
- **Failed:** read the failed step's error and log before you retry.

From the CLI, `sted status <run>` shows what the run is waiting for, and `sted resume <run>` continues it. See the [CLI commands for runs](cli.md#runs) and [gate review](app.md#gate-review).

## Imported backlog issues do not appear

Open **Project settings → Integrations** for the project you are importing into. If you have permission to manage integrations, test the connection there; otherwise ask a project Superuser or Admin. Only complete connections appear in the Import tab.

For GitHub, Jira, and Azure DevOps, check sign-in to `gh`, `acli`, or `az` on the **Stedra server host**. A login on your desktop is not shared with a remote server. If using a token instead, check the environment variable named by `secret_env`; do not paste the token into settings. See [provider requirements and fields](api.md#project-backlog-integrations).

If the connection works, clear the issue search and check its configured project, repository, or filters. Demo fixtures are separate from live tracker issues.

## The run finished but changes are not on the default branch

The run's output says where the work is. It stays off the default branch when:

- the workflow opened a pull request instead;
- the default branch changed since the feature started;
- your checkout has files the merge would overwrite; or
- merging is turned off in the configuration.

Review the changes, then merge the branch or pull request yourself. See [where completed work goes](cli.md#where-completed-work-goes).
