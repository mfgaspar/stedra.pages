# Episode 2 — How Do I Give an AI Coding Agent Project Context Before It Starts?

**Target runtime:** 4:45–5:30 (about 640 spoken words at a measured 125–135 words per minute)  
**Format:** Screen-led, voiceover-led, 16:9  
**Search question / intent:** How do I set project intent and constraints before asking an agent to build something?  
**Evidence status:** The series map ties this topic to one anecdotal Spec Kit issue about explicit architectural guidance in an existing project. It does not directly establish demand for Stedra’s Intention & Foundation feature or this exact query. **Editorial hypothesis:** project-intention guidance is a useful way to answer the broader project-context question. The issue is not representative research.

## Learning outcome

Viewers will be able to distinguish reusable project guidance from the requirements of one feature, identify assumptions that need a human decision, and understand that Stedra’s Intention & Foundation conversation is separate from a feature workflow run. They will not mistake guidance for complete requirements, an approval, or a guarantee of a good result.

## Cross-role relevance

- **Developers:** contribute architectural, compatibility, and repository constraints.
- **Project managers:** make project goals, scope boundaries, and decision owners visible.
- **Vibe coders:** provide the agent with durable context and call out unresolved questions instead of relying on one broad prompt.

## Narration

### 0:00–1:00 — Set up the context problem

An agent can only work with the context it can access and the instructions it receives. CB-5 is a seeded demo item titled “Demonstrate the blocked code-review gate.” Its title and scripted run do not tell us the project's durable goals, constraints, or decision owners.

We will use it only to distinguish a single work item from reusable project guidance. It is illustrative local data, not a customer request or independently verified run.

The research behind this lesson includes one report from a Spec Kit user asking for clearer architectural guidance in a complex existing project. That is a useful prompt for this lesson, not evidence that this is a widespread problem or a high-volume search.

### 1:00–1:40 — Separate project guidance from a feature request

Think in two layers. Project guidance is reusable: the goals, terminology, constraints, and decisions that matter across future work. A feature specification is local: what this one change should accomplish, how a person will recognize the expected behavior, and what remains uncertain.

For CB-5, we can see an individual feature item and its review gate. We should not infer project-wide architecture or requirements from this sample title. In real work, guidance can inform a feature, but it cannot substitute for that feature's acceptance criteria.

### 1:40–2:25 — Explain Intention & Foundation accurately

Stedra’s Intention & Foundation is a project-level conversation with the configured coding agent. As decisions emerge, the agent can draft or update relevant documents under the project’s `.intention/` directory. The interface shows the conversation alongside workspace documents so a person can inspect the guidance.

This session is not a feature workflow run. It is a way to develop project context. It does not automatically merge or publish its documents, and it does not decide that every suggestion is correct. A person should review the resulting guidance and use the project’s usual controls for changes.

### 2:25–3:25 — Work through useful questions

Before discussing a feature, ask what the project is for, which users or systems it must support, what behavior should remain unchanged, and which constraints are important. Then separate known facts from open choices.

For a real project, “preserve existing behavior” may be an important constraint, but only the people responsible for that project can confirm it. Do not infer such rules from the CB-5 fixture or present an unconfirmed assumption as project guidance.

Reusable guidance should be specific enough to help later work and modest enough to stay maintainable. If a rule is uncertain, label it as an assumption and ask who can confirm it. Do not turn a guess into a project-wide instruction just because it sounds plausible.

### 3:25–4:05 — Show the perspectives working together

A developer can explain an existing interface contract, data boundary, or compatibility concern. A project manager can clarify the user goal, scope, and who owns a product decision. A vibe coder can describe the desired outcome in everyday language, ask the agent to surface missing context, and check the resulting documents before using them.

No role needs to know every implementation detail to contribute. The point is to make relevant knowledge visible and to keep responsibility for decisions with the people who understand their consequences.

### 4:05–5:10 — Bridge to feature work, with limits

CB-5 is already a seeded sample at a review gate; this footage does not show its original request or prove how its context was prepared. In real work, a person still clarifies the feature or bug and reviews its own specification. Guidance may inform that conversation, but it does not make a vague request complete by itself.

The project docs describe an isolated branch for Foundation work, and say those documents are not published or merged automatically. Isolation is useful for inspecting work separately, but it is not a guarantee of correctness or conflict-free changes. Review the documents and follow your team’s normal review process.

Join me in episode three as we follow a feature or bug from clarification into a specification, plan, and reviewable run.

## Timestamped storyboard and capture notes

| Time | Screen-led visual and on-screen text | Capture notes |
| --- | --- | --- |
| 0:00–1:00 | CB-5 title card beside **“What context is project-wide? What belongs to this item?”** Keep **DEMO / ILLUSTRATIVE** visible. | Do not imply the seeded title or run reveals real project intent. |
| 1:00–1:40 | Two-panel concept: **Reusable project guidance** vs. **This feature’s specification**. Add short examples labeled as questions, not approved requirements. | Do not show the examples as committed Stedra project guidance. Avoid unsupported claims about search demand. |
| 1:40–2:25 | If available, show an authentic Intention & Foundation view and document panel; otherwise use a neutral diagram of **conversation ↔ workspace documents**. | Verify the exact screen and redact private paths/content. Public guide screenshots are demo material; label them **DEMO / ILLUSTRATIVE**. Do not stage a new session or imply an actual document was authored for this episode. |
| 2:25–3:25 | Overlay prompts: **What must stay true? What is unknown? Who decides?** | Keep prompts editorial examples. Do not invent project guidance or a decision attributed to the CB-5 fixture. |
| 3:25–4:05 | Three role labels contribute different context to one shared project-guidance card. | These are explanatory role moments, not testimonials or observed Stedra users. |
| 4:05–5:00 | Diagram the separation: **Foundation conversation** and **feature workflow** as separate tracks; finish with **Guidance informs work; it does not replace requirements or review.** | Do not depict Foundation as a run pipeline. Do not claim automatic merge/publish or guaranteed correctness. |
| 5:00–5:15 | End card: **Next: Clarify a feature or bug request**. | Keep this end card to the next-episode CTA until the series destination is verified. |

## First-party sources

- [How Stedra works](https://mfgaspar.github.io/stedra/docs/software-factory/)
- [Stedra app guide](https://mfgaspar.github.io/stedra/docs/app/)
- [Spec Kit issue #806](https://github.com/github/spec-kit/issues/806) — one anecdotal report about architectural context, not representative research.
- [Approved series map and episode evidence](README.md)
- [AI Software Factory audience research](../../research/ai-software-factory-audience-research.md)

## Next-step CTA

**Next episode:** “How Do I Manage a Feature or Bug from Request to Reviewable Work?”  

## Production notes (not for narration)

- CB-5 is seeded demo data. Do not infer project-wide guidance from its title or scripted output, and do not represent it as a customer request.
- The Stedra app guide is a candidate destination for the series CTA; verify its public route before publication. Until confirmed, use only the next-episode CTA in narration and on the end card; do not include an app-guide URL or QR code.
