# Episode 6 — How Can I Inspect What an AI Coding Agent Actually Did?

**Target runtime:** 4:45–5:30 (about 650 spoken words at a measured 125–135 words per minute)  
**Format:** Screen-led, voiceover-led, 16:9  
**Search question / intent:** How do I inspect an agent run’s steps and changes before deciding what to do next?  
**Evidence status:** The audience research note cites individual Claude Code reports about post-edit verification and checks that missed a regression. They are anecdotal reports about another tool, not representative research or direct evidence about Stedra’s run-step view. **Editorial hypothesis:** teaching viewers to inspect execution and separate it from verification is useful. Autocomplete suggestions and issue reports are directional or anecdotal, never search volume or representative demand.

## Learning outcome

Viewers will inspect a selected run’s steps, bounded logs, changed files, and reported token/cost information. They will distinguish evidence that execution occurred from actual test results, independent code review, and a release decision.

## Cross-role relevance

- **Developers:** inspect the diff and step evidence, then run the checks and review required by the project.
- **Project managers:** trace what happened and identify what remains before a handoff or release decision.
- **Vibe coders:** look beyond an agent’s completion message to see which files changed and what still needs human verification.

## Narration

### 0:00–0:55 — Look beyond “the agent finished”

An agent’s final message is a summary, not a complete review. To understand what happened, inspect the run itself: its steps, activity, logs, changed files, and any reported usage. Then ask a different question: what independent evidence shows the change behaves as intended?

Our running request—“Add CSV export to reports”—is still hypothetical. The readiness report did not verify it as a real demo item, and no run was started. Any local seeded screens are demo or illustrative, not evidence of a live run, real test result, or customer change.

### 0:55–1:50 — Start with the run and its steps

On a Stedra work-item page, the run details can include ordered run history, workflow steps, step status, activity, and bounded logs. Select the run you mean to inspect; an item may have more than one attempt. Then move through the steps and read their status and summaries in context.

A workflow is a configured series of steps. Seeing that a step ran tells you something about execution. It does not tell you that the step’s output is correct. If a step failed or the run paused, follow the error or requested decision rather than relying on the overall status alone.

### 1:50–2:45 — Read logs as limited evidence

Stedra presents human-readable activity and bounded command output. Expand result details when they are available, and look at the relevant operation, outcome, duration, and path. The log is intentionally bounded; it is not necessarily a full shell transcript. Treat a summary as a clue to inspect, not as proof that every required check passed.

For a hypothetical export, a reviewer might look for which files changed and whether the implementation appears to match the confirmed scope. If logs mention a command, that still does not establish that the right tests ran, that they covered the expected behavior, or that an independent reviewer accepted the change.

### 2:45–3:35 — Inspect changed files and reported usage

Use the selected run or step’s file details to inspect what changed. The item-wide Changed files view represents the current net branch or worktree files; step details can help connect a change to part of the execution. Read the diff in the context of the specification and the project’s conventions.

The app can also show execution details such as model, agent, duration, token counts, and reported cost. These are reported usage details. They are useful for understanding a run, but they are not necessarily a spend cap or an independently verified invoice. Unknown rates are unavailable, and the interface keeps them distinct from reported cost.

### 3:35–4:30 — Separate execution from verification

Keep four things separate: execution evidence, verification results, code review, and release readiness. A finished run means execution completed. A verification result, when available, is a separate signal; the app documentation explicitly allows completed execution to coexist with a Blocked or Buggy verification status. The current-branch assessment is about Git integration, not a behavioral compatibility or CI assessment.

So do not present a scripted review report or placeholder test matrix as proof. The sample UI can include those placeholders, and production readiness identifies sample runs and their reports as illustrative. Use the project’s actual tests and CI, independent code review, and release controls.

### 4:30–5:20 — Close with an inspection habit

A developer can trace a diff to its step and run appropriate tests. A project manager can summarize what happened and make the remaining verification visible. A vibe coder can read the changed files and ask for help understanding them rather than accepting a completion message on trust.

The Stedra record helps explain execution; it does not replace judgment or prove that a release is safe. In our next lesson, the final one, we will cover the setup choices that should come after you understand this operating model.

## Timestamped storyboard and capture notes

| Time | Screen-led visual and on-screen text | Capture notes |
| --- | --- | --- |
| 0:00–0:55 | Title card **“The agent finished. What do you know?”** Then a simple split: **execution evidence ≠ verification**. Show hypothetical request card only if labeled. | Persistent **DEMO / ILLUSTRATIVE** on local seeded UI. Do not imply a real CSV-export run or customer result. |
| 0:55–1:50 | Verified run detail page: ordered run history, selected run, steps, status, activity. | Exact example screens were not verified during readiness. Confirm them before capture; if unavailable, use a labeled schematic. Do not fabricate a run. |
| 1:50–2:45 | Zoom to a step’s activity and bounded Result details; overlay **“Summary and bounded output are clues—not complete proof.”** | Do not expose private paths or command text. Preserve the documented bounded-log behavior; avoid implying full transcripts are shown in the UI. |
| 2:45–3:35 | Show selected-step files and item-wide Changed files; then usage fields with **reported** label. | Do not invent values. Demo usage is illustrative. Distinguish reported cost from rates/estimates; do not claim a budget enforcement feature. |
| 3:35–4:30 | Four labeled cards: **execution · verification · code review · release readiness**. Place sample test matrix and scripted report under **PLACEHOLDER / EXCLUDE AS PROOF**. | Readiness explicitly warns that sample run reports and test matrices are placeholders/scripted. Never present them as real test outcomes or independent assessment. |
| 4:30–5:20 | Role callouts, then end card: **Next: Set up and configure after understanding the workflow**. | CTA points to episode 7. Avoid implying a completed run is correct or release-ready. |

## First-party sources

- [Stedra app guide](https://mfgaspar.github.io/stedra/docs/app/)
- [How Stedra works](https://mfgaspar.github.io/stedra/docs/software-factory/)
- [Troubleshooting](https://mfgaspar.github.io/stedra/docs/troubleshooting/)
- [Claude Code issue #115484](https://github.com/anthropics/claude-code/issues/115484) — one anecdotal request for post-edit verification, not representative research.
- [Claude Code issue #116965](https://github.com/anthropics/claude-code/issues/116965) — one anecdotal report about a missed regression, not evidence about Stedra.
- [Approved series map and episode evidence](README.md)
- [AI Software Factory audience research](../../research/ai-software-factory-audience-research.md)

## Next-step CTA

**Next episode:** “How Do I Set Up Stedra and Connect a Coding Agent?”

## Production notes (not for narration)

- The public docs describe the UI, but the production-readiness check did not walk through this exact item/run. Verify the exact screens before capture; use labeled illustrative diagrams if no verified screen is available.
- Mark local seeded UI **DEMO / ILLUSTRATIVE**. Exclude placeholder test matrices and scripted review reports as evidence of quality; do not show invented usage figures.
- The app guide is a candidate public destination for a later series-wide CTA. Its public route is unverified; do not include an unverified URL in spoken narration or the end card.
