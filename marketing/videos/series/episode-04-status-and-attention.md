# Episode 4 — What Does “Needs attention” Mean in an AI Work Queue?

**Target runtime:** 4:45–5:30 (about 630 spoken words at a measured 125–135 words per minute)  
**Format:** Screen-led, voiceover-led, 16:9  
**Search question / intent:** How do I read Stedra work status and know when a person needs to act?  
**Evidence status:** The audience research note describes status and paused-work recovery as useful topics and cites one adjacent-tool issue about token and cost circuit breakers. Neither source establishes demand for Stedra’s “Needs attention” label. **Editorial hypothesis:** teaching viewers to interpret status and attention signals is useful; autocomplete and individual issue reports are directional or anecdotal, not search volume or representative demand.

## Learning outcome

Viewers will distinguish visible queue statuses and action-needed signals from assumptions about progress or quality. They will know to open an item, read its current reason and available action, and respond only to the specific decision presented.

## Cross-role relevance

- **Developers:** locate a run or technical issue that needs inspection, then read the relevant step or error.
- **Project managers:** find where a decision, input, or follow-up is waiting and coordinate the person who can provide it.
- **Vibe coders:** tell the difference between an item still pending, work underway, and a request for their attention instead of guessing from a badge.

## Narration

### 0:00–0:55 — Read a queue as a prompt to investigate

An AI work queue is useful when it helps answer two practical questions: what is happening, and where might a person need to act? A status label is a starting point for investigation, not a verdict about whether the work is good.

We will use “Add CSV export to reports” as a hypothetical example throughout this series. The production-readiness report did not verify this request as a real demo item. Any local seeded screen we show is demo or illustrative content, not a live customer task or a verified run.

Start with the dashboard. Stedra’s queue can show items that need you first, status filters, an Action needed filter and count, and actions that depend on the item’s status. Read the item and its current details before deciding what the label means for you.

### 0:55–1:50 — Keep different states distinct

Pending means the item has not been started. Running work is different: an execution is underway. Stopped or blocked work is not the same as completed work, and “Needs attention” is a signal to look for a person-facing reason or action. The exact action depends on the item’s state and current run.

The app can also have statuses such as Buggy or Completed. In the documented interface, completed describes execution; verification can still report Blocked or Buggy when work remains or a check fails. So do not read “Completed” as “ready to release,” and do not assume every waiting item needs the same response.

### 1:50–2:45 — Filter, open, and inspect

A practical pass is simple. First, use the Action needed filter if you want to focus on items that need attention. Then open one item and look at its latest run, if it has one. Read the specific status, reason, and available action. A retry, resume, answer, plan review, or start action represents a different situation; it is not interchangeable with the others.

If a run is paused, inspect the step and its evidence before responding. If a run failed, read the failed step’s error and logs before retrying. If start reports an error, read that reason before trying again. Troubleshooting guidance identifies examples such as server capacity or a project setting required by a workflow; check the actual message rather than guessing.

### 2:45–3:40 — Understand a configured review gate

A configured human gate is one specific reason a run may wait for someone. When a workflow reaches that gate, the app presents the requested decision, supporting material, changed files, and the available responses. Permissions determine who can approve particular gates.

Read the evidence and the named decision before choosing. Approval continues the run; rejection has only the configured effect, such as abort, skip, or retry, when that effect is available for the gate. Do not assume every gate offers rejection, that every run has a gate, or that a gate proves code quality. If the display shows a different request—such as a clarification—answer that request rather than treating it as a generic approval.

### 3:40–4:35 — Make the signals useful across roles

For a developer, the signal may lead to a failed step, a changed file, or a missing input that needs technical judgment. For a project manager, it can identify which person needs to clarify scope or make a decision. For a vibe coder, it can answer the immediate question, “Should I wait, read something, or respond?”

These are different ways of acting on the same work record. The dashboard tells you where to look; the item and run details give you more context. If the next action is unclear, stop and inspect before starting another run.

### 4:35–5:20 — Close with honest boundaries

Status is operational information, not independent verification. A queue label does not tell you that acceptance criteria passed, that code review is complete, or that a change is safe to ship. Use the evidence that is actually present, then follow your project’s review, testing, and release practices.

Keep the CSV-export idea hypothetical: no real item or run has been confirmed for this example. In the next episode, we will use a queue with competing requests and show how people—not an automatic ranking—decide what should proceed.

## Timestamped storyboard and capture notes

| Time | Screen-led visual and on-screen text | Capture notes |
| --- | --- | --- |
| 0:00–0:55 | Queue overview. Overlay **“Status is a prompt to investigate—not a quality verdict.”** Persistent label **DEMO / ILLUSTRATIVE** on local seeded UI; show the hypothetical export request only on a separate labeled card. | Capture only verified screens. Do not represent the CSV request as a real item or imply that a sample run is live customer work. |
| 0:55–1:50 | Status words appear one at a time: **Pending · Running · Stopped · Blocked · Needs attention · Completed**. Separate **execution status** from **verification outcome**. | Use labels accurately and avoid inventing a universal mapping. “Completed” is not release readiness; verification may still be Blocked or Buggy. |
| 1:50–2:45 | Show Action needed filter/count, open an item, then point to its reason and available action. | A demo screenshot is illustrative. Do not click an action that starts, retries, or resumes work. If a specific reason is not visible, use a labeled explanatory card rather than invent one. |
| 2:45–3:40 | Show a verified configured gate only if available; frame the requested decision, supporting material, changed files, and actual available responses. | Gate behavior is configuration-specific. Do not imply generic rejection behavior; rejection can only be described as its configured available effect. Never invent a gate screen or options. |
| 3:40–4:35 | Three concise role callouts—developer, project manager, vibe coder—point to inspect, coordinate, and respond actions on one shared queue. | Role examples are explanatory, not testimonials or observed users. |
| 4:35–5:20 | Return to queue and close on **“Inspect the reason. Then choose the next action.”** End card: **Next: How should a team choose what proceeds?** | Keep CTA directed to episode 5. Avoid any unverified app-guide destination in spoken audio. |

## First-party sources

- [Stedra app guide](https://mfgaspar.github.io/stedra/docs/app/)
- [Troubleshooting](https://mfgaspar.github.io/stedra/docs/troubleshooting/)
- [How Stedra works](https://mfgaspar.github.io/stedra/docs/software-factory/)
- [Approved series map and episode evidence](README.md)
- [AI Software Factory audience research](../../research/ai-software-factory-audience-research.md)

## Next-step CTA

**Next episode:** “How Should a Team Choose What an AI Agent Works on Next?”

## Production notes (not for narration)

- Keep all local seeded screens marked **DEMO / ILLUSTRATIVE**. The production-readiness report verified overview/API data but did not walk through this episode’s specific item or gate details; verify screens and available actions before capture.
- The app guide is a candidate public destination for a later series-wide CTA. Its public route remains unverified; do not put it in spoken narration or an end-card URL until checked.
