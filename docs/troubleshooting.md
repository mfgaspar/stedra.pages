# Troubleshooting

## sted or the coding agent is not found

Run `sted check` in the project checkout. If your shell cannot find `sted`, follow the [installation guide](../README.md#install) and make sure the directory where `uv` installs tools is on your `PATH`. If the CLI cannot find the agent, check its executable and sign-in method in [coding agent setup](coding-agents.md).

## The app cannot connect or a project is missing

Check that the Stedra server is running and confirm its URL in the app's server switcher. Reconnect or sign in again if the session has expired. If the server is reachable but a project is missing, confirm you selected the right server and that the project is registered and visible to your account. See [servers and sign-in](app.md#servers-and-sign-in).

## A work item will not start

Open the work item and read the start error or reason before retrying. It may be waiting for server capacity, or the selected workflow may require a test command in the project's settings. If a control is disabled, focus or hover over it to see whether a role is required. Authoring is not available in the mobile companion; switch to a wider window. See the [app guide](app.md#screens).

## A run is paused or failed

Open the work item's latest run. A paused run may be waiting for a gate decision or an answer; inspect the step and its evidence before you act. If the run failed, read the failed step's error and logs before retrying. From the CLI, `sted status <run>` shows what the run is waiting for, and `sted resume <run>` continues a paused run when the required choice or input is available. See the [CLI commands for runs](cli.md#runs) and [gate review](app.md#gate-review).

## Imported backlog issues do not appear

Open **Project settings → Integrations** for the project you are importing into. If you have permission to manage integrations, test the connection there; otherwise ask a project Superuser or Admin. Only complete connections appear in the Import tab.

For GitHub, Jira, and Azure DevOps, check sign-in to `gh`, `acli`, or `az` on the **Stedra server host**. A login on your desktop is not shared with a remote server. If using a token instead, check the environment variable named by `secret_env`; do not paste the token into settings. See [provider requirements and fields](api.md#project-backlog-integrations).

If the connection works, clear the issue search and check its configured project, repository, or filters. Demo fixtures are separate from live tracker issues.

## The run finished but changes are not on the default branch

Check the run output for the branch and worktree or a pull request. A configured GitHub pull request can replace the local merge. A local fast-forward also will not happen if it is disabled or if the branches or checkout no longer permit it. Review the changes before merging; see the [CLI run reference](cli.md#runs).
