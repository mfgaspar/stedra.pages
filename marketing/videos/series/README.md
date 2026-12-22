# Stedra video series: episode map

Seven standalone, search-led lessons for developers, project managers, and vibe coders. Each uses the same illustrative request so viewers can follow one idea through an AI Software Factory while seeing where people make decisions and inspect work.

## Running example and evidence boundaries

The series uses **“Add CSV export to reports”** as a hypothetical running example only. The production-readiness check did not confirm that this item or a corresponding report exists in the demo, and no run was started. Do not present it as a real demo item, completed run, report, test result, or customer example. If any scenes use seeded or scripted demo content, label it as illustrative; exclude placeholder test matrices and scripted review reports as proof of software quality.

Workflows may be explained briefly as repeatable steps that support repeatability and reliability through more consistent, inspectable execution—not as authorship, a guarantee of correctness, or a replacement for human review, CI, or release approval. This series does not teach workflow authoring or configuration.

Audience evidence is directional: YouTube autocomplete suggestions are not search-volume or popularity data, and individual issue reports about adjacent tools are anecdotal, not representative research. Use them as prompts for useful lessons, not demand claims. See the [audience research note](../../research/ai-software-factory-audience-research.md).

## Episodes

### 1. What Is an AI Software Factory? Where Does the Human Stay in the Loop?

- **Audience question / search intent:** What is an AI Software Factory, and how does human-in-the-loop development work?
- **Useful outcome:** Get a short orientation to the basic cycle—people set intent and make consequential decisions; agents perform bounded work; people inspect the result. Know that an agent finishing is not proof that work is correct or ready to ship.
- **Running-example scene:** Introduce the hypothetical CSV-export request as a simple example of work moving from a person's intent toward a reviewable change. Keep it conceptual; do not imply it is a real Stedra item or run.
- **Why it matters across roles:** Developers see where to inspect and verify changes; project managers see how a request can become trackable work with explicit decision points; vibe coders see how to use agents without giving up judgment or review.
- **Research traceability:** The [research note](../../research/ai-software-factory-audience-research.md) records autocomplete suggestions for AI Software Factory and coding-agent tutorials. These suggest tutorial interest, but do not directly evidence interest in human-in-the-loop development. **Editorial hypothesis:** the human-in-the-loop framing is included as a useful instructional lens, not as an autocomplete-supported interest claim. Suggestions are directional, not volume evidence.
- **First-party Stedra sources:** [How Stedra works](https://mfgaspar.github.io/stedra/docs/software-factory/), [Stedra app guide](https://mfgaspar.github.io/stedra/docs/app/).

### 2. How Do I Give an AI Coding Agent Project Context Before It Starts?

- **Audience question / search intent:** How do I set project intent and constraints before asking an agent to build something?
- **Useful outcome:** Separate durable project guidance from the requirements of one feature, and identify assumptions that a person should clarify before implementation.
- **Running-example scene:** For the hypothetical export request, state the intended user benefit and constraints—such as preserving existing report behavior—and call out any unresolved product choice for a human to settle.
- **Why it matters across roles:** Developers contribute architectural and compatibility constraints; project managers clarify scope and acceptance expectations; vibe coders translate a broad idea into a goal and questions rather than relying on a vague prompt.
- **Research traceability:** The [research note](../../research/ai-software-factory-audience-research.md) cites a Spec Kit issue about needing explicit architectural guidance in an existing project ([#806](https://github.com/github/spec-kit/issues/806)). The episode's project-context question is grounded in that anecdotal report, not evidence of prevalence.
- **First-party Stedra sources:** [How Stedra works](https://mfgaspar.github.io/stedra/docs/software-factory/), [Stedra app guide](https://mfgaspar.github.io/stedra/docs/app/).

### 3. How Do I Manage a Feature or Bug from Request to Reviewable Work?

- **Audience question / search intent:** How do I turn a feature request or bug into work an AI coding agent can act on and a person can review?
- **Useful outcome:** Follow clarification into a specification or plan and understand how that work can enter execution. Workflows are briefly described as repeatable steps that support consistency and inspection, not as the source of the feature's authorship.
- **Running-example scene:** Walk through the hypothetical CSV-export request as an example: clarify expected behavior, identify acceptance questions, and show the handoff toward implementation without claiming that a real run or report was produced.
- **Why it matters across roles:** Developers can spot technical gaps before implementation; project managers can make scope and acceptance visible; vibe coders can see a practical path from an idea to concrete, reviewable work.
- **Research traceability:** The [research note](../../research/ai-software-factory-audience-research.md) records the autocomplete suggestion “spec driven development tutorial” and a Spec Kit issue requesting a spec-only feedback stage after premature code edits ([#2328](https://github.com/github/spec-kit/issues/2328)). The suggestion is directional and the issue anecdotal.
- **First-party Stedra sources:** [Stedra app guide](https://mfgaspar.github.io/stedra/docs/app/), [How Stedra works](https://mfgaspar.github.io/stedra/docs/software-factory/).

### 4. What Does “Needs attention” Mean in an AI Work Queue?

- **Audience question / search intent:** How do I read Stedra work status and know when a person needs to act?
- **Useful outcome:** Distinguish work that is pending, active, waiting, blocked, or asking for attention, and use the displayed reason to decide what needs follow-up instead of treating a status label as proof of progress or quality.
- **Running-example scene:** Show an explicitly illustrative queue view for the hypothetical export request and explain what a person would check if it were waiting for input or marked “Needs attention.” Do not claim the sample item exists in the demo.
- **Why it matters across roles:** Developers can find a gate or failure needing technical input; project managers can see where a decision or clarification is holding work; vibe coders can tell whether to respond, inspect, or wait.
- **Research traceability:** An adjacent-tool [issue #4142](https://github.com/microsoft/agent-framework/issues/4142) asks for token/cost circuit breakers, while the [research note](../../research/ai-software-factory-audience-research.md) discusses status and paused-work recovery as a useful intent. **Editorial hypothesis:** neither source directly mentions Stedra's “Needs attention” label or this queue-reading question.
- **First-party Stedra sources:** [Stedra app guide](https://mfgaspar.github.io/stedra/docs/app/), [Troubleshooting](https://mfgaspar.github.io/stedra/docs/troubleshooting/).

### 5. How Should a Team Choose What an AI Agent Works on Next?

- **Audience question / search intent:** When several feature and bug tasks compete, how do people decide what should proceed?
- **Useful outcome:** Make a deliberate human choice using urgency, dependencies, available context, and review capacity. A visible gate or queue does not mean Stedra automatically prioritizes competing work.
- **Running-example scene:** Compare the hypothetical CSV-export request with an illustrative bug report, then make the trade-off explicit: which one proceeds first and what information or person is needed for the other?
- **Why it matters across roles:** Developers contribute dependency and risk information; project managers communicate priority and sequencing; vibe coders can understand why not every plausible request should start at once.
- **Research traceability:** The [research note](../../research/ai-software-factory-audience-research.md) cites an anecdotal Codex issue describing collision risk when threads appeared to share a checkout ([#28238](https://github.com/openai/codex/issues/28238)). **Editorial hypothesis:** that report concerns parallel-work isolation, not how a team prioritizes competing tasks.
- **First-party Stedra sources:** [Stedra app guide](https://mfgaspar.github.io/stedra/docs/app/), [How Stedra works](https://mfgaspar.github.io/stedra/docs/software-factory/).

### 6. How Can I Inspect What an AI Coding Agent Actually Did?

- **Audience question / search intent:** How do I inspect an agent run's steps and changes before deciding what to do next?
- **Useful outcome:** Read step activity, logs, and changed files as execution evidence; distinguish these from independently verified tests, code review, and release readiness. Reported usage is information to inspect, not necessarily a spend limit.
- **Running-example scene:** Use a clearly labeled illustrative run view to show where a viewer would inspect steps and a diff for the hypothetical export request. Do not frame sample reports, placeholder test matrices, or scripted output as real run evidence.
- **Why it matters across roles:** Developers can review implementation details and verification gaps; project managers can trace what happened and what remains; vibe coders can understand what an agent changed rather than relying only on its completion message.
- **Research traceability:** The [research note](../../research/ai-software-factory-audience-research.md) cites anecdotal Claude Code reports requesting post-edit verification ([#115484](https://github.com/anthropics/claude-code/issues/115484)) and describing checks that missed a regression ([#116965](https://github.com/anthropics/claude-code/issues/116965)). **Editorial hypothesis:** these support inspection and verification concerns, but do not directly ask about Stedra's run-step view.
- **First-party Stedra sources:** [How Stedra works](https://mfgaspar.github.io/stedra/docs/software-factory/), [Troubleshooting](https://mfgaspar.github.io/stedra/docs/troubleshooting/), [Stedra app guide](https://mfgaspar.github.io/stedra/docs/app/).

### 7. How Do I Set Up Stedra and Connect a Coding Agent?

- **Audience question / search intent:** After understanding the operating model, how do I configure a coding agent and project to get started?
- **Useful outcome:** Identify the setup decisions and prerequisites for connecting an agent and configuring a project, then know where to verify setup. Keep this to an orientation, not an exhaustive settings tour.
- **Running-example scene:** Return to the hypothetical CSV-export request only to illustrate which project and agent setup would need to be in place before such work could be attempted. Do not start a run or imply the example is present in the demo.
- **Why it matters across roles:** Developers can check agent and project prerequisites; project managers can understand which setup dependencies affect a team; vibe coders can follow a bounded first step without mistaking configuration for a guarantee of successful output.
- **Research traceability:** The [research note](../../research/ai-software-factory-audience-research.md) records observed YouTube autocomplete suggestions “ai software factory setup” and “ai coding agent setup,” directly supporting this setup topic. They are directional suggestions, not volume evidence.
- **First-party Stedra sources:** [Coding-agent setup](https://mfgaspar.github.io/stedra/docs/coding-agents/), [Stedra app guide](https://mfgaspar.github.io/stedra/docs/app/), [Troubleshooting](https://mfgaspar.github.io/stedra/docs/troubleshooting/).

## Suggested CTA

Use one CTA: **“Explore the Stedra app guide.”** Candidate destination: [mfgaspar.github.io/stedra/docs/app/](https://mfgaspar.github.io/stedra/docs/app/). **Pending public-path verification before publication**; confirm the page is publicly reachable and is the most appropriate getting-started destination at production time.
