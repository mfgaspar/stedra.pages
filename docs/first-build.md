# Your first build

Pick a small, real change in a project you know. You describe it, review what Stedra understood, and get finished work on its own Git branch.

```mermaid
flowchart LR
  Describe["Describe<br/>the change"] --> Spec["Stedra writes<br/>a spec"]
  Spec --> Review{"You review"}
  Review -->|Approve| Build["Plan<br/>and build"]
  Build --> Check["Check<br/>against the spec"]
  Check --> Result["Finished work<br/>on a branch"]
  classDef decide fill:#fbe9e3,stroke:#c13a17,color:#0e0e14
  class Describe,Review decide
```

Not installed yet? [Install Stedra](install.md) first. Want to look around without touching your code? [Try the demo](demo.md).

## Add your project

**Before you start:** The project you add must already be a Git repository. Run `sted init` from your local clone of the GitHub project you want Stedra to work on. This prepares and registers that checkout; it does not create the remote GitHub repository.

To see the available CLI commands, run:

```bash
sted --help
```

Then, in that project checkout, run:

```bash
sted init
```

The Stedra server does not need to be running. Stedra uses Git branches and worktrees to keep each run isolated. Commit any new project instructions so your team gets them too.

## Build it in the app

1. Open your project from **Projects**. Not there? Add it with **New project**.
2. Choose **New Feature / Bug**, then describe the change in your own words, such as "Add a CSV export to the reports page".
3. Answer the agent's questions, then confirm the title and specification it proposes. With an agent other than Claude Code or GitHub Copilot, switch to **Edit** and write them yourself.
4. Choose **Add and start**.
5. When the item says it needs you, open it, read what Stedra understood, and approve.

Stedra carries on from there. You can close the app; the server keeps working.

## Build it from the terminal

Say what you want, and which command runs your tests:

```bash
sted build "Add a CSV export to the reports page" -i allowed_tools="Bash(npm test)"
```

Replace `npm test` with your own test command. Stedra prints a line as each step finishes. It stops to show you what it understood: approve to continue.

## While it runs

Stedra may stop again to suggest extra skills for your agent, or if its code review finds something serious. Otherwise it runs to the end.

The work happens on its own branch and in its own folder, so your files stay as they are.

## What you get

When it finishes you have the spec, the code, its tests and a record of each step.

Next: [follow the run, review it and merge](review.md).
