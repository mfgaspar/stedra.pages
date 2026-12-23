# Episode 1 — What Is an AI Software Factory? Where Does the Human Stay in the Loop?

**Target runtime:** 4:45–5:30 (about 680 spoken words at a measured 125–135 words per minute)  
**Format:** Screen-led, voiceover-led, 16:9  
**Search question / intent:** What is an AI Software Factory? (Directional autocomplete topic.) Where does the human stay in the loop? (Editorial hypothesis.)
**Evidence status:** The audience research note records the YouTube autocomplete suggestions “ai software factory tutorial” and “ai coding agents tutorial.” These directly support only directional interest in AI Software Factory/coding-agent tutorials. The human-in-the-loop framing is an editorial hypothesis; the observed suggestions do not directly support that specific question. None of this is search volume, popularity, or proof of demand.

## Learning outcome

By the end, viewers can describe a practical AI Software Factory cycle: people set project intent and define a piece of work; an agent performs bounded tasks through a configured process; people make consequential decisions and inspect what happened. They will also know that gates and isolated workspaces support oversight but do not prove correctness or readiness to ship.

## Cross-role relevance

- **Developers:** see where to bring technical constraints, inspect a change, and independently verify it.
- **Project managers:** see how an idea becomes explicit work with visible decisions and follow-up.
- **Vibe coders:** see how to use an agent while retaining judgment rather than treating its answer as a finished product.

## Narration

### 0:00–0:55 — Start with the delivery problem

We will use CB-5, a seeded local demo item titled “Demonstrate the blocked code-review gate.” It is an illustrative scenario, not customer work. Its sample run is paused at a code-review approval gate, where a scripted review says critical or high findings remain.

We will inspect the gate without approving or rejecting it. The sample report is not an independent review or proof of code quality.

An AI Software Factory is a way to organize software work around people, coding agents, and a repeatable delivery path. The aim is not to hand a vague sentence to an agent and hope. It is to make context, steps, decisions, and evidence easier to see.

### 0:55–1:45 — Define the operating model

In Stedra, project-level guidance and individual feature or bug work are separate parts of that picture. People establish goals and constraints for a project. For a particular request, they clarify the outcome and review a proposed title and specification. If they choose to start it, Stedra runs a configured workflow against the repository.

A workflow is a repeatable sequence of work steps. In plain terms, it gives a team a consistent path to follow and a place to inspect progress. We will not author or configure one in this series; the important idea here is repeatability, not automation for its own sake.

### 1:45–2:45 — Explain human-in-the-loop

Human-in-the-loop means people remain part of the consequential decisions. A person can decide what the request means, resolve an open product question, choose whether to start work, respond at a configured review gate, and examine the resulting changes.

That does not mean a person must type every line, or that a gate automatically catches every problem. A gate is a decision point in a configured process. It is not a certificate of correctness. A person still needs to review the work using the standards appropriate to the project.

For CB-5, a person can inspect the review and decide whether the configured process continues or stops. We will not make that choice in the video, and the scripted findings do not establish whether the code is correct.

### 2:45–3:35 — Make the example concrete

The CB-5 screen is a snapshot of one point in a sample cycle: the run has visible steps, a scripted review, a human decision point, and changed-file details. It is not a record of customer work or a verified delivery.

Any product footage of CB-5 must remain labeled **DEMO / ILLUSTRATIVE**. Do not present its scripted report, changed files, or placeholder tests as real quality evidence.

### 3:35–4:25 — Connect the roles

Each role has a useful place in this loop. A developer can surface compatibility constraints, inspect the proposed specification and diff, and run the project’s real checks. A project manager can make scope and acceptance expectations visible, identify who needs to decide an open question, and track where work is waiting. A vibe coder can turn an idea into a series of questions, review the proposed work, and learn what changed instead of relying only on an agent’s summary.

These are different perspectives on shared work, not three separate processes. Good project context and a clear request help everyone have a more useful conversation.

### 4:25–5:20 — State the boundaries and next step

Stedra can keep workflow steps, activity, changed files, and other run evidence together for inspection. Branches and worktrees isolate feature changes so they can be examined separately. Isolation reduces interference; it does not guarantee there will be no conflicts.

And seeing a finished run does not prove the software is correct. A Stedra run record is not a replacement for code review, CI, release approval, or production monitoring. Check the actual changes, run the checks your project requires, and make release decisions through your normal controls.

That is the useful mental model: people define intent and make decisions; agents help carry out bounded work; people inspect and verify before release. Join me in the next episode to look at project intention and reusable guidance.

## Timestamped storyboard and capture notes

| Time | Screen-led visual and on-screen text | Capture notes |
| --- | --- | --- |
| 0:00–0:55 | Show CB-5's title and **Needs Attention** status, with **DEMO / ILLUSTRATIVE** label; introduce the paused review gate. | CB-5 is seeded local demo data. Do not call it customer work or a real quality report. |
| 0:55–1:45 | Clean diagram: **Project guidance → clarified work → configured steps → human review → inspection**. Define “AI Software Factory” and “workflow” in captions. | Diagram is explanatory, not a product UI. If adding an app view, use an authentic, verified screen and label seeded content **DEMO / ILLUSTRATIVE**. |
| 1:45–2:45 | Show CB-5's actual paused `review-approval` step and scripted summary; highlight **inspect · decide**. | Do not click **Approve & Plan** or **Reject (Abort)**. A scripted review is not an independent code review. |
| 2:45–3:35 | Trace the sample item's visible pipeline and changed-file summary; label the view **DEMO / ILLUSTRATIVE**. | Do not imply that this footage documents a customer delivery or verified test result. |
| 3:35–4:25 | Three brief role callouts—developer, project manager, vibe coder—point to shared moments in the same cycle. | Use role labels and concise text, not staged testimonials or assumed customer personas. |
| 4:25–5:00 | Show an evidence checklist: **changed files · review · CI · release approval · monitoring**. End on “Execution evidence is not proof of correctness.” | Product screenshots may show sample data and scripted output. Exclude placeholder test matrices and scripted review reports as proof. Do not imply that Stedra replaces independent safeguards. |
| 5:00–5:20 | End card: **Next: Project intention and reusable guidance**. | Keep this end card to the next-episode CTA until the series destination is verified. |

## First-party sources

- [How Stedra works](https://mfgaspar.github.io/stedra/docs/software-factory/)
- [Stedra app guide](https://mfgaspar.github.io/stedra/docs/app/)
- [Approved series map and episode evidence](README.md)
- [AI Software Factory audience research](../../research/ai-software-factory-audience-research.md)

## Next-step CTA

**Next episode:** “How Do I Give an AI Coding Agent Project Context Before It Starts?”  

## Production notes (not for narration)

- CB-5 is a seeded local demo item with scripted run/review content. Do not act on its gate or present its files, reports, or test placeholders as quality proof. Hide local paths and reported usage values in footage.
- The Stedra app guide is a candidate destination for the series CTA; verify its public route before publication. Until confirmed, use only the next-episode CTA in narration and on the end card; do not include an app-guide URL or QR code.
