# Episode 3 — How Do I Manage a Feature or Bug from Request to Reviewable Work?

**Target runtime:** 4:45–5:30 (about 660 spoken words at a measured 125–135 words per minute)  
**Format:** Screen-led, voiceover-led, 16:9  
**Search question / intent:** How do I turn a feature request or bug into work an AI coding agent can act on and a person can review?  
**Evidence status:** The audience research note records “spec driven development tutorial” as a YouTube autocomplete suggestion and cites one Spec Kit issue requesting a spec-only feedback stage after premature code edits. These signals are directional and anecdotal, not search-volume or prevalence evidence. **Editorial hypothesis:** the broader request-to-reviewable-work framing is a useful lesson; the exact query’s demand is unmeasured.

## Learning outcome

Viewers will be able to describe the day-to-day path from an idea through clarification, a proposed title and specification, human confirmation, an optional start decision, and inspection of a configured run. They will understand that workflows are repeatable steps—not authorship—and that execution records do not establish correctness or release readiness.

## Cross-role relevance

- **Developers:** identify technical gaps in a request and inspect the proposed spec, plan, and changes.
- **Project managers:** make the outcome, scope, and acceptance questions visible before work begins.
- **Vibe coders:** turn a broad idea into a reviewable proposal and choose whether to keep it pending or start it.

## Narration

### 0:00–0:40 — Start with a request, not a result

We will use CB-5, the existing seeded item “Demonstrate the blocked code-review gate.” Its run is already paused at a review gate in the local demo. This is illustrative sample data, not a customer task or a new run made for this video.

The useful question is not just, “Can an agent write this?” It is, “What does the requester mean, what would count as the expected behavior, and where can a person review the work?” CB-5 illustrates the review point; its original request is not being recreated or claimed as real.

### 0:40–1:40 — Clarify before confirming

Stedra’s new-work flow lets a person choose Feature or Bug and describe the idea in a temporary conversation. The agent can ask focused questions and propose a title and specification. The user reviews that proposal and confirms it before adding the item.

For any new request, useful questions identify scope, observable behavior, and edge cases. The video will use generic prompts rather than invent requirements for CB-5 or claim that its sample specification came from a real requester.

If a feature’s intended outcome or observable, testable acceptance criteria are missing or materially ambiguous, the app guide says it needs discussion rather than an invented assumption. The person who understands the product context should clarify it.

### 1:40–2:25 — Tell the spec apart from the plan

A specification says what the work is meant to accomplish and gives people a basis for review. A plan describes an approach to carrying it out. A configured Stedra workflow can include stages such as specifying, clarifying, planning, implementing, and converging; the exact steps depend on the workflow.

The important distinction is that confirming a proposed title and specification is a human action, while planning and implementation can be steps in a later run. The feature conversation is temporary; it does not silently save a draft. Make sure the proposal is ready before confirming.

### 2:25–3:10 — Choose whether work starts

After confirmation, the person can choose **Add only** or **Add and start**. Add only creates a pending item outside the queue. Add and start attempts to begin its configured workflow. That difference matters: describing a request is not the same as authorizing execution.

For a team, this is a useful moment to check scope, priority, and who will be available to review. For an individual, it is a chance to pause if an important question is still open. Stedra does not automatically decide which competing request matters most.

### 3:10–4:10 — Describe workflows briefly

A workflow is a configured sequence of steps for a type of work. Think of it as a repeatable route, not a magic prompt and not a guarantee that every run will be identical or correct. Reuse can make handoffs and activity easier to inspect.

This lesson is not about creating or editing workflows. We are following the work from the requester’s point of view: clarify the request, review the proposed specification, decide whether to start, and then inspect the run that actually happened.

At a configured human gate, the app can present a requested decision with supporting material and available responses. Gates depend on the configured workflow and permissions. Do not assume every item has the same gate or that a gate verifies every requirement.

### 4:10–5:20 — Inspect the work and keep safeguards

If a run begins, inspect its run history, workflow steps, activity, bounded logs, and changed files. The information can help explain what happened. It is not, by itself, proof that the feature meets its requirements.

In CB-5, the paused review step and visible file summary show where a person can inspect a sample run. The report and files are scripted demo content, not proof that requirements were met. For real work, compare the actual change with confirmed scope and acceptance criteria, then use the project's real tests and code review. Stedra does not replace CI, release approval, or production monitoring.

That is the day-to-day loop: clarify, review the spec, make a human start decision, and inspect the resulting work. Join me in the next episode to read work status and understand what “Needs attention” asks a person to do.

## Timestamped storyboard and capture notes

| Time | Screen-led visual and on-screen text | Capture notes |
| --- | --- | --- |
| 0:00–0:40 | Show CB-5's title and paused review-gate status with a persistent **DEMO / ILLUSTRATIVE** label. | It is an existing seeded item; do not imply it is a customer request or a run created for this video. |
| 0:40–1:40 | Show the authentic New work item form without sending a message; overlay **Describe → clarify → proposed title/spec → person confirms**. | Do not type, submit, add, or start a new item. Keep prompts generic; do not invent an agent reply. |
| 1:40–2:25 | Split-screen definitions: **Specification: intended outcome / observable acceptance**; **Plan: proposed approach**. Then show a generic, labeled sequence of possible workflow stages. | Explain that configured workflow steps vary. Do not imply a fixed or guaranteed pipeline for all projects. |
| 2:25–3:10 | Show two typographic choices: **Add only → pending** and **Add and start → attempts a run**. Pause on the human choice. | If showing live UI, verify current labels and behavior first. Do not click through or start work during capture. |
| 3:10–4:10 | Diagram a repeatable route, then mark a generic configured gate as **decision point, not correctness guarantee**. | Do not teach workflow authoring, YAML, hooks, or tuning. Show a real gate only if verified; sample gate output must be labeled illustrative. |
| 4:10–5:10 | Show CB-5's actual pipeline and paused gate, then evidence checklist: **run steps · changed files** vs. **code review · CI · release approval · monitoring**. | Persistent **DEMO / ILLUSTRATIVE**. The run and review report are scripted; do not present them as real verification or quality evidence. |
| 5:10–5:30 | End card: **Next: Read status and “Needs attention”**. | Keep this end card to the next-episode CTA until the series destination is verified. |

## First-party sources

- [Stedra app guide](https://mfgaspar.github.io/stedra/docs/app/)
- [How Stedra works](https://mfgaspar.github.io/stedra/docs/software-factory/)
- [Spec Kit issue #2328](https://github.com/github/spec-kit/issues/2328) — one anecdotal request for a spec-only feedback stage, not representative research.
- [Approved series map and episode evidence](README.md)
- [AI Software Factory audience research](../../research/ai-software-factory-audience-research.md)

## Next-step CTA

**Next episode:** “What Does ‘Needs attention’ Mean in an AI Work Queue?”  

## Production notes (not for narration)

- CB-5 is a seeded local demo item with scripted run/review data. Do not click its gate controls, start or otherwise change work, or present its report/files as independently verified.
- The Stedra app guide is a candidate destination for the series CTA; verify its public route before publication. Until confirmed, use only the next-episode CTA in narration and on the end card; do not include an app-guide URL or QR code.
