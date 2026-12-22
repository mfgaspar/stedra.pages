# Stedra YouTube Promo and Training Series

## Intent

Attract prospective Stedra users by making AI Software Factories and human-in-the-loop development concrete and useful. Produce one attention-grabbing YouTube promo and a connected training series that answers practical questions across developers, project managers, and vibe coders.

The promo should earn attention with a clear problem and product proof. The series should teach viewers how to think about and operate this approach, not just advertise Stedra or tour screens. The user asked to plan before production; no video, voiceover, or capture should be produced until this design is approved.

## Goals

- Reach people researching AI Software Factories, coding-agent workflows, spec-driven development, and human review of AI-generated work.
- Give each video a useful, standalone answer while connecting the series through one believable feature request.
- Make human decisions and inspectable evidence central to the story.
- Serve developers, project managers, and vibe coders in one shared series, with examples that make each role's perspective visible rather than separate tracks.
- Provide a clear next step from the promo into the series and from the series into Stedra's getting-started path.

## Non-goals

- Building or changing Stedra, its website, or its documentation.
- Teaching viewers to author or customize workflows.
- Replacing setup documentation, CI, code review, release approval, or production monitoring.
- Promising that agents, gates, or Git worktrees make code correct, conflict-free, or safe to ship.
- Claiming quantitative search demand from autocomplete suggestions or anecdotal issue reports.

## Anti-goals

- A vague “AI will build everything” message or a generic agent hype montage.
- A long feature inventory that does not show a viewer problem being solved.
- A training course that assumes only developers matter or that makes project managers and vibe coders passive observers.
- Presenting seeded demo content, placeholder test results, model-reported usage, or an agent's completion message as independent proof of software quality.

## Audience and evidence

The user named developers, project managers, and vibe coders, especially people interested in AI Software Factories and human-in-the-loop development. The primary business outcome is attention that can turn into Stedra adoption; the exact CTA destination is a production-time call based on which public demo or quickstart is available.

The audience research note is [AI Software Factory audience research](../../../marketing/research/ai-software-factory-audience-research.md). A YouTube autocomplete snapshot surfaced setup/tutorial searches for AI Software Factories and coding agents, spec-driven development tutorials, and beginner vibe-coding topics. It is directional evidence, not search volume. Public issue reports from adjacent tools highlight questions around human review, verification, project context, changing requirements, isolation, and usage. Those reports are anecdotal, not representative market research.

Use these questions as content hypotheses, not claims about ranking or popularity:

- How do I set up and use an AI Software Factory?
- How do I turn an idea into an actionable specification?
- Where does a person review or approve agent work?
- How do I verify AI-generated changes before shipping?
- How do I give an agent enough context in an existing project?
- How should a team handle changing requirements and parallel work?
- How do I see what an agent did, what needs attention, and what it cost?

## Approaches

### Promo video

1. **The factory story:** polished concept-led film contrasting scattered requests with repeatable delivery. Strong positioning, but limited product proof.
2. **Hook plus real product proof — selected:** begin with a familiar development pain, state the AI Software Factory promise, and show one feature or bug moving through a human-reviewed, inspectable Stedra flow. This best balances attention, credibility, and a useful next step.
3. **The shared-team story:** follow a project manager, vibe coder, and developer through one request. Relatable across roles, but harder to keep concise and risks feeling staged before viewers understand the product.

The user selected the second direction in the visual comparison.

### Training series

1. **Concept-first:** teach AI Software Factory and human-in-the-loop principles before introducing Stedra. Strong education, but weaker immediate proof of how to apply the ideas.
2. **Search-led useful lessons around one example — selected:** each episode answers a practical audience question while following one request through the work. This balances discovery, usefulness, and product proof.
3. **Product-tour tutorials:** begin with setup and screens. Familiar for existing users, but less relevant to newcomers and contrary to the requested learning order.

The user selected the search-led direction and delegated topic prioritization to research and the content builder.

## Content shape

### Promo

- One screen-led, voiceover-ready YouTube video; proposed target length: 75–90 seconds.
- Open on a recognizable request or coordination problem, not a brand slate.
- Show the human setting project intent and making a meaningful decision at a review point.
- Show a credible result: a branch/worktree and inspectable changes or step evidence.
- End with one CTA into the training series and an available Stedra getting-started route.
- Do not suggest that an AI run is automatically correct, tested, or ready to release.

### Shared training series

Use one realistic feature or bug request throughout. Each episode should stand alone, answer a useful question, and show the collaboration between roles.

1. **What is an AI Software Factory, and where does the human stay in the loop?** A practical mental model and honest boundaries, with a brief Stedra example.
2. **Start with intention.** Establish project goals, constraints, and reusable guidance before delivery work.
3. **Manage features and bugs day to day.** Create or import work, clarify the request, and understand the spec/plan handoff.
4. **Read the status and “Needs attention.”** Interpret the queue, active runs, gates, and blocked or waiting work.
5. **Decide what proceeds next.** Explain human decisions across competing items and why a visible gate is not the same as automatic prioritization.
6. **Inspect what the agent actually did.** Review step activity, logs, changed files, and reported usage; distinguish execution evidence from verification and release readiness.
7. **Set up and configure after understanding the operating model.** Connect a coding agent, configure a project, and run an appropriate first build.

Explain workflows briefly where they help viewers understand repeatability and reliability. Do not teach workflow creation, YAML, hooks, or workflow tuning in this series.

## Production decisions

- **Format (builder call):** screen-led, no talking-head requirement, with concise narration, on-screen labels, and accurate captions. Keep scripts voiceover-ready so the narration source can be chosen during production.
- **Language (builder call):** English, matching the existing site and this planning conversation.
- **Video framing (builder call):** YouTube landscape 16:9, 1080p master; provide caption files and short-form cutdowns only if the core edit can be reused without compromising clarity.
- **Example (builder call):** use one small, believable feature or bug with moments for each role. Prefer a live demo capture when available; otherwise clearly identify illustrative/demo data.
- **CTA (builder call):** choose the single most reliable public next step after confirming demo/quickstart availability. Do not promise sign-up, deployment, or an integration that has not been verified.
- **Brand (builder call):** use Stedra's existing logo, color palette, fonts, and product UI; do not invent product screens, usage figures, test results, or customer testimonials.

## Constraints and risks

- The current workspace is Stedra's public-facing static site and documentation, not the Stedra application. The shared local app page was unavailable during planning.
- Existing product screenshots can show seeded demo data. Some demonstrated run reports and test matrices are placeholders; they must not be presented as live integrations, actual test results, or independent assessments.
- The workflow reference states that a workflow is a versioned list of steps; configured workflows and human gates support repeatability and review, but do not guarantee correctness.
- Search suggestions are not volume data. Validate interest after publication using available YouTube impressions, click-through rate, retention, and CTA activity; do not invent targets before a baseline exists.
- A reliable screen-capture environment and final voice-recording method must be confirmed before production.

## Deliverables

- Approved promo concept, script, storyboard, and capture/edit notes.
- Shared series outline, episode scripts, storyboards, and capture/edit notes.
- One finished promo and the finished training episodes, with YouTube-ready titles, descriptions, thumbnails, and captions.
- A lightweight publishing/measurement plan tied to the actual CTA route.

## What remains for the builder

After approval, write a production plan covering research-to-script validation, capture environment and scenario, recording/editing, captions and thumbnails, technical exports, publishing order, and post-publication measurement. Confirm which demo environment and voice-recording option are available before recording. Keep the finished videos evidence-based and aligned to the approved scripts. Do not modify the Stedra product or public site as part of this work.
