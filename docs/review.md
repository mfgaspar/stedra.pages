# Follow, review and merge

Stedra works on its own and stops when it needs you. Here is how to see where it is, answer it, and bring the finished work into your project.

## Follow a run

The states you will see most:

| State | What it means for you |
|---|---|
| Running | Nothing to do. |
| Waiting (*paused* in the terminal) | It needs your answer to go on. |
| Completed | The steps finished. Look at the result. |
| Failed | A step stopped with an error. Read it, then retry. |

### Follow it in the app

Items that need you are at the top of the project. Open one to see its steps on the left; select a step to see what the agent did, the files it changed and what it cost.

### Follow it in the terminal

```bash
sted status                 # your recent runs
sted status <run>           # each step, with its time and cost
sted trace <run>            # what the agent did
sted changes <run>          # which files changed
```

`<run>` is the id from the first command.

## Answer a review

At a review, the run waits. Nothing continues until someone decides, however long that takes.

```mermaid
flowchart LR
  Wait["Run waits"] --> Read["Read what it did"]
  Read --> Decide{"Your decision"}
  Decide -->|Approve| Go["Run continues"]
  Decide -->|Reject| Stop["Run stops, or does<br/>what the workflow says"]
  classDef decide fill:#fbe9e3,stroke:#c13a17,color:#0e0e14
  class Decide decide
```

Ask yourself: is this what I meant? Is anything missing? Is it doing more than I asked? A wrong turn is cheapest to fix here, before any code is written.

### Decide in the app

Open the item. The review shows the document or change first, then what approving and rejecting will do. On a team server, approving needs the Tech lead role.

### Decide in the terminal

A build in your terminal asks you directly. For one running in the background, answer with:

```bash
sted resume <run> --choice approve
```

Use `--choice reject` to turn it down.

## If the checks find a problem

Stedra compares the code with the spec before it calls the work done. When something is still open, the work is not merged and you are told why:

- **Buggy:** a check still fails, or a task is unfinished. Read the reason, then retry.
- **Blocked:** something is missing that Stedra can't provide, such as a tool or a manual check. Sort that out, then retry.

### Retry in the app

Open the item, read the reason at the top, and choose **Retry**.

### Retry from the terminal

```bash
sted resume <run>                               # a step failed
sted run automated-retry --feature <feature>    # work remains
```

For a bug fix, use `bugfix-retry` instead of `automated-retry`.

## Get your changes

The finished work is already committed on its own branch. What happens next depends on your project:

```mermaid
flowchart TB
  Done["Work is complete"] --> PR{"Connected to GitHub?"}
  PR -->|Yes| Remote["Pull request,<br/>ready for you to review"]
  PR -->|No| FF{"Has your main branch<br/>changed meanwhile?"}
  FF -->|No| Main["Added to your<br/>local main branch"]
  FF -->|Yes| Branch["Waits on its branch<br/>for you to merge"]
```

- **Pull request.** If the project is on GitHub and its `gh` tool is signed in, review and merge the pull request as usual.
- **Local merge.** Otherwise Stedra adds the work to your local main branch. Nothing is pushed.
- **Left on its branch.** If that can't be done safely, Stedra leaves your main branch alone and prints the commands to review and merge.

Prefer to merge everything yourself? See [where completed work goes](cli.md#where-completed-work-goes).
