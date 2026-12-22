# AI Software Factory audience research

**Captured:** 2026-12-22  
**Purpose:** Inform a Stedra YouTube promo and a practical training series aimed at developers, project managers, and vibe coders interested in AI Software Factories and human-in-the-loop development.

## Summary

Lead with a concrete job—turning a feature request into reviewable work—rather than an abstract definition of an AI Software Factory. Make the promo useful and demonstrable: show a person setting intent, correcting or approving a plan, following a run, and inspecting its evidence.

The available signal is directional, not a demand estimate. YouTube autocomplete surfaced tutorial, setup, spec-driven development, and beginner-oriented coding-agent queries. No search-volume figures were available. Individual public issue reports point to concerns about review, verification, existing-project context, changing requirements, isolation, and runaway usage.

## Observed search suggestions

On 2026-12-22, querying the [YouTube suggestions endpoint](https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&hl=en&gl=us&q=ai%20software%20factory) returned suggestions including:

- “ai software factory setup,” “ai software factory tutorial,” “ai software factory with claude code”
- “ai coding agents tutorial,” “ai coding agent workflow,” “ai coding agent setup”
- “spec driven development tutorial,” “spec driven development claude code,” “spec driven development github copilot”
- “vibe coding for beginners,” “vibe coding production apps”

These are autocomplete suggestions for English/US settings. They are not measured query counts, popularity rankings, or proof of adoption intent. Suggestions can change. Google Trends returned HTTP 429 during research, and Keyword Planner volume data was not available.

## High-value search intents

Priority here means fit with Stedra and the intended adoption story, **not measured search demand**.

| Search intent / likely question | Useful content response | Evidence and limits |
| --- | --- | --- |
| Set up an AI Software Factory | Show a first small request end to end, then distinguish agent setup from Stedra app/server setup. | Setup/tutorial autocomplete above. Stedra’s [coding-agent guide](https://mfgaspar.github.io/stedra/docs/coding-agents/) documents supported agents and setup. |
| Turn a request into an actionable specification | Follow a PM’s request through clarification, specification, plan, and tasks; show a human correcting an assumption before implementation. | Spec-driven tutorial autocomplete. A [Spec Kit issue](https://github.com/github/spec-kit/issues/2328) describes wanting a spec-only feedback stage after an agent edited code prematurely; one report, not representative research. |
| Keep a human in control | Show where a person pauses, reviews evidence, and approves or rejects a consequential next step. | A [Codex issue](https://github.com/openai/codex/issues/21975) requests human fallback for an automated review denial. This is a user request about Codex, not a Stedra capability claim. |
| Verify AI-generated work before shipping | Demonstrate acceptance criteria, actual test evidence, untested areas, human review, and CI; distinguish “the agent finished” from “the work is ready.” | [Claude Code issue #116965](https://github.com/anthropics/claude-code/issues/116965) reports a regression after checks that did not measure correctness; [issue #115484](https://github.com/anthropics/claude-code/issues/115484) asks for post-edit verification. These are individual reports. |
| Use an agent in an existing project | Show how project intent and constraints inform a feature plan, then have an engineer inspect it. | A [Spec Kit issue](https://github.com/github/spec-kit/issues/806) reports needing more explicit architectural guidance for a complex existing project. Stedra describes its existing-repository delivery path in [How Stedra works](https://mfgaspar.github.io/stedra/docs/software-factory/). |
| Handle changing requirements | Show a human-directed change and inspect the updated specification and diff; be explicit about any manual reconciliation. | A [Spec Kit issue](https://github.com/github/spec-kit/issues/4156) describes lost history and cleanup work after requirements changed. Do not imply Stedra automatically reconciles every requirement change. |
| Run parallel work without collisions | Explain per-feature branches/worktrees and show people inspecting branches and resolving overlap. | A [Codex issue](https://github.com/openai/codex/issues/28238) describes collision risk when threads appeared to share a checkout. Worktrees reduce interference but do not eliminate merge conflicts. |
| Understand usage and recover paused work | Show run status, a human gate, logs, and reported usage; explain how to inspect and resume, and distinguish reporting from a hard spend limit. | A [Microsoft Agent Framework issue](https://github.com/microsoft/agent-framework/issues/4142) requests token/cost circuit breakers. Stedra documents reported usage and run recovery in [How Stedra works](https://mfgaspar.github.io/stedra/docs/software-factory/) and [Troubleshooting](https://mfgaspar.github.io/stedra/docs/troubleshooting/). |

## Content recommendation

Produce a 75–90 second, screen-led promo with a strong opening problem and a real, focused product walkthrough. Show the same useful promise across roles: a request becomes a reviewable change, while the human retains decision points and can inspect what happened. Close with one next step into the training series.

Make the series search-led and useful in standalone episodes, but connect it through one running example. Start with the AI Software Factory / human-in-the-loop idea, then cover project intention, day-to-day features and bugs, status and “Needs attention,” choosing what proceeds, and inspecting executed steps. Put setup and configuration later, after viewers understand the operating model. Explain workflows briefly as a way to make work repeatable; do not teach workflow authoring in this series.

Keep claims bounded: Stedra records workflow activity, reported usage, and changed files, but does not replace code review, CI, release approval, or production monitoring. Do not promise that human gates or worktrees make generated code correct or conflict-free.

## Sources and methodology

- Stedra first-party materials: [site](https://mfgaspar.github.io/stedra/), [How Stedra works](https://mfgaspar.github.io/stedra/docs/software-factory/), [coding-agent setup](https://mfgaspar.github.io/stedra/docs/coding-agents/), and [troubleshooting](https://mfgaspar.github.io/stedra/docs/troubleshooting/).
- Search suggestions: YouTube suggestions endpoint, queried 2026-12-22 for `ai software factory`, English/US.
- User needs: public issue reports linked in the table. These are anecdotal and about adjacent tools; they identify questions worth answering, not market prevalence or features Stedra should claim.
- No quantitative search-volume dataset was obtained. Validate audience response with YouTube impressions, click-through rate, retention, and visits to the Stedra quickstart/demo after publication.
