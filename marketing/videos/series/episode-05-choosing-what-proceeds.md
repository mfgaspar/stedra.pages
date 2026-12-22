# Episode 5 — How Should a Team Choose What an AI Agent Works on Next?

**Target runtime:** 4:45–5:30 (about 640 spoken words at a measured 125–135 words per minute)  
**Format:** Screen-led, voiceover-led, 16:9  
**Search question / intent:** When several feature and bug tasks compete, how do people decide what should proceed?  
**Evidence status:** The audience research note includes one anecdotal Codex issue describing collision risk when threads appeared to share a checkout. That is about parallel-work isolation, not team prioritization. **Editorial hypothesis:** helping people make an explicit choice across competing items is useful. The issue is not representative research, and autocomplete/issues are directional or anecdotal, never search volume or representative demand.

## Learning outcome

Viewers will make an explicit, human decision across competing work by considering impact, urgency, dependencies, context, and review capacity. They will understand that Stedra exposes work and actions but does not automatically decide which competing task deserves priority or should start next.

## Cross-role relevance

- **Developers:** surface dependencies, technical risk, and whether there is enough context to start.
- **Project managers:** make trade-offs and sequencing visible, and identify who owns a decision.
- **Vibe coders:** avoid starting every promising idea at once and choose a tractable next piece of work.

## Narration

### 0:00–0:55 — Two requests, one decision

Suppose a team has two requests: add CSV export to reports, and fix an illustrative bug where a report date is displayed in the wrong time zone. Both sound reasonable. Which should proceed first?

Both requests are hypothetical teaching examples. The production-readiness report did not verify the export item or this bug as real demo work. Any seeded UI shown here is demo or illustrative content, not evidence that either task exists or ran.

The key point is that a queue can show work, statuses, and actions; it cannot know the full business context that makes one request more important today. A person or team must choose.

### 0:55–1:50 — Gather decision inputs

Before starting either request, compare a few things. What user impact does each address? Is one time-sensitive? Does either depend on another change or on an unanswered product question? Is enough context available for an agent to make a useful attempt? And who will have time to review what comes back?

These questions do not produce a universal scoring formula. They make the trade-off discussable. For example, a date display bug might be urgent if it affects current reports; an export feature might be more valuable if a reporting deadline is approaching. We have no verified evidence for either premise here, so treat them as possible context, not facts about a real team.

### 1:50–2:45 — Use the queue without outsourcing judgment

In Stedra, a dashboard can show a queue, an Action needed filter, status-specific actions, and a sortable Priority column. Those views help people find and compare work. A sortable column is not the same as automatic prioritization, and sorting does not decide what a person should start.

If a team records priority, look at that information and ask whether it still reflects the current need. Then inspect the item itself. Is it pending, waiting on input, blocked, or already running? A pending item may be startable, while an item needing a response may need that response first. The action available depends on its state.

### 2:45–3:40 — Make the human choice explicit

For our hypothetical pair, imagine the team learns that the date bug affects a report needed tomorrow, while the export request has an unresolved question about which report formats to include. A human might choose the bug first, ask someone to clarify the export scope, and leave the feature pending. Another team with different evidence might choose differently.

What matters is recording the reason and the next human action. Stedra does not automatically infer the deadline, resolve the scope question, or choose the winning task. Use the available controls deliberately: starting work is a person’s decision, and an item can remain pending while context is gathered.

### 3:40–4:35 — Include every role in the trade-off

A developer can identify a technical dependency or warn that the bug fix needs a compatibility check. A project manager can compare deadlines, user impact, and the people available to review. A vibe coder can make the intended outcome concrete and ask for clarification before inviting an agent to act.

No one needs to make the decision in isolation. A quick shared conversation can surface the missing fact that changes the order. The best next task is not necessarily the easiest or the one with the most visible progress; it is the work the team deliberately chooses and can responsibly review.

### 4:35–5:25 — Parallel work is not a shortcut

Starting several tasks at once is not automatically faster. Separate branches and worktrees help isolate changes and reduce interference, but they do not remove dependencies or guarantee that concurrent work will merge cleanly. More active work also means more review to coordinate.

So choose the next item based on current context and the team’s capacity, then inspect the resulting run in the next lesson. We will look at what the agent actually did—steps, logs, changed files, and reported usage—without mistaking execution evidence for verification or release readiness.

## Timestamped storyboard and capture notes

| Time | Screen-led visual and on-screen text | Capture notes |
| --- | --- | --- |
| 0:00–0:55 | Two separate cards: **“Add CSV export to reports”** and **“Fix report time-zone display”**. Each says **HYPOTHETICAL / ILLUSTRATIVE**. Overlay: **“Which proceeds—and why?”** | Neither item was verified in readiness. Use cards, not fabricated work-item rows. |
| 0:55–1:50 | Decision checklist: **impact · urgency · dependencies · context · review capacity**; show deadlines as hypothetical conditions only. | Do not turn editorial conditions into claims about a real backlog, user, or deadline. |
| 1:50–2:45 | If a verified dashboard screen is used, point to queue, Action needed, status action, and sortable Priority column. Add **“People decide; the view supports comparison.”** | Mark local seeded UI **DEMO / ILLUSTRATIVE**. Do not claim automatic ranking, priority assignment, or recommendations not documented. |
| 2:45–3:40 | Animate the explicit hypothetical choice: **Bug first · clarify export scope · keep feature pending**. Show the human making the selection. | Text animation only; do not show a fabricated automation or change a demo item. Different evidence can justify a different choice. |
| 3:40–4:35 | Three role callouts contribute one decision input each to the same choice. | Keep this a shared-team example, not staged testimonials. |
| 4:35–5:25 | Simple two-branch graphic with **“reduces interference ≠ conflict-free”**; then end card: **Next: Inspect steps, logs, changes, and reported usage**. | Do not claim worktree isolation eliminates collisions. Keep CTA directed to episode 6. |

## First-party sources

- [Stedra app guide](https://mfgaspar.github.io/stedra/docs/app/)
- [How Stedra works](https://mfgaspar.github.io/stedra/docs/software-factory/)
- [Codex issue #28238](https://github.com/openai/codex/issues/28238) — one anecdotal report about apparent shared-checkout collisions, not prioritization evidence.
- [Approved series map and episode evidence](README.md)
- [AI Software Factory audience research](../../research/ai-software-factory-audience-research.md)

## Next-step CTA

**Next episode:** “How Can I Inspect What an AI Coding Agent Actually Did?”

## Production notes (not for narration)

- Preserve the distinction between sorting/viewing a priority column and deciding what proceeds. Do not claim Stedra automatically prioritizes, sequences, or resolves dependencies.
- Keep both work requests explicitly hypothetical; production readiness did not verify either one. Keep local seeded UI labeled **DEMO / ILLUSTRATIVE**.
- The app guide is a candidate public destination for a later series-wide CTA; verify its public route before including a link in published metadata or on screen.
