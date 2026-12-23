# Stedra YouTube Promo and Training Series Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Produce one adoption-focused YouTube promo and a seven-episode, search-led Stedra training series for developers, project managers, and vibe coders interested in AI Software Factories and human-in-the-loop development.

**Architecture:** Use one believable feature request as the running example across a screen-led, voiceover-ready promo and seven standalone lessons. Research informs search intent; first-party Stedra docs constrain product claims; approved scripts drive capture and editing; final exports and upload metadata are packaged separately from ignored raw footage.

**Tech Stack:** Existing Stedra demo/app in a browser; existing local screen-recording and video-editing/encoding tools; Markdown scripts and checklists; MP4 exports with SRT captions. Do not add dependencies. Use FFmpeg/ffprobe only if already available; otherwise use an existing editor or ask before installing anything.

**Spec:** [Stedra YouTube Promo and Training Series design](../specs/2026-12-22-stedra-youtube-content-design.md)

## Global Constraints

- Audience: developers, project managers, and vibe coders; make one shared series without role-specific tracks.
- The promo uses the selected hook-plus-real-product-proof direction; target 75–90 seconds.
- The series uses the selected search-led approach and the existing seeded local demo item CB-5 as its running example; label the item and its scripted run/review data **DEMO / ILLUSTRATIVE**.
- Series order: AI Software Factory and human-in-the-loop orientation; intention; day-to-day feature/bug work; status and “Needs attention”; choosing what proceeds; inspecting executed steps; setup and configuration.
- Explain workflows briefly as a repeatability/reliability aid; do not teach workflow authoring, YAML, hooks, or workflow tuning.
- English; YouTube landscape 16:9, 1080p master; screen-led, concise narration, on-screen labels, and accurate captions.
- Do not invent product screens, usage figures, test results, integrations, or testimonials, and do not claim that gates/worktrees guarantee correctness or eliminate conflicts.
- Keep raw capture in `marketing/videos/raw/`; do not track raw footage or private recordings.
- The workspace is not a Git repository; do not run `git add` or `git commit`.

## Review Focus

1. **Seeded or placeholder data shown as live proof:** capture QA must identify demo data and exclude placeholder test results or clearly label them.
2. **Human oversight presented as automatic prioritization or correctness:** script review must distinguish human decisions, execution evidence, verification, and release readiness.
3. **One or more audience roles treated as secondary:** each episode review must confirm that developers, project managers, and vibe coders can see their role in the shared example.
4. **Jargon makes the series unusable to a broad audience:** episode review must define AI Software Factory, human-in-the-loop, and workflow terms at first relevant use.
5. **Broken or misleading next step:** release QA must open and verify the final CTA destination and ensure it matches the current public Stedra path.

---

### Task 1: Verify production readiness

**Files:**
- Create: `marketing/videos/.gitignore`
- Create: `marketing/videos/production-readiness.md`

**Interfaces:**
- Consumes: [audience research note](../../../marketing/research/ai-software-factory-audience-research.md), approved [design](../specs/2026-12-22-stedra-youtube-content-design.md), available Stedra demo/app.
- Produces: a go/blocked report recording the verified demo route, sample-data caveats, available capture/encoding tools, and voice-recording option. Later tasks use it as their recording gate.

- [ ] **Step 1: Check the current Stedra demo route**

Open the available app and verify that the intended path can show project intention, a feature or bug item, status/attention, a human review point, and inspectable run steps or changes. Do not expose credentials, private repository information, or personal data.

- [ ] **Step 2: Classify visible data and evidence**

Record which screens use live versus seeded data. Confirm whether run reports, tests, integrations, and usage figures are actual or illustrative. Mark unsupported/placeholder views as excluded from product proof.

- [ ] **Step 3: Check existing capture and narration tools**

Run `command -v ffmpeg` and `command -v ffprobe`; record availability without installing anything. Confirm whether a usable screen recorder/editor and an approved human voice recording are available. If no voice source is available, record that decision as blocked and ask before substituting synthetic voice or captions-only.

- [ ] **Step 4: Ignore raw media locally**

Add `/raw/` and `/working/` to `marketing/videos/.gitignore`; keep final exports outside those ignored directories.

- [ ] **Step 5: Record the readiness decision**

Write `marketing/videos/production-readiness.md` with the app URL/route (no secrets), verified screen sequence, data caveats, tool availability, voice source, and `GO` or `BLOCKED` for capture.

**Check:** Proceed with script work either way, but do not record or edit product proof unless the app/demo is accessible and its data is understood. If blocked, ask for the missing demo/voice choice; do not substitute static screenshots as if they were live footage.

### Task 2: Map search intent into the shared series

**Files:**
- Create: `marketing/videos/series/README.md`

**Interfaces:**
- Consumes: approved [design](../specs/2026-12-22-stedra-youtube-content-design.md), [audience research](../../../marketing/research/ai-software-factory-audience-research.md).
- Produces: the approved seven-episode map, running example, role coverage, source links, proposed titles, and one CTA. Tasks 3–5 use this map as their content contract.

- [ ] **Step 1: Write the seven-episode learning map**

Order the lessons as:
1. AI Software Factory and human-in-the-loop mental model.
2. Start with project intention.
3. Manage features and bugs day to day.
4. Read status and “Needs attention.”
5. Decide what proceeds next.
6. Inspect what the agent executed.
7. Set up and configure after understanding the operating model.

- [ ] **Step 2: Map each lesson to a search question and evidence**

For every episode, record one audience question, the useful answer, a link to the first-party Stedra guide that supports product claims, and any relevant research-note evidence. Mark autocomplete and issue reports as directional/anecdotal; do not call them popular or high-volume keywords.

- [ ] **Step 3: Define the running feature/bug example and role moments**

Use the existing seeded CB-5 review-gate item throughout. Do not import or create work, start a run, or click its gate actions. State how a developer, project manager, and vibe coder each benefit or contribute without splitting the series into role tracks.

- [ ] **Step 4: Define the series CTA and workflow explanation**

Include a short workflow-as-repeatability explanation in the relevant lesson; exclude workflow authoring. Propose one getting-started CTA and mark it pending verification against the available public demo/quickstart.

**Check:** All seven episodes have a distinct audience question, learning outcome, example step, supporting source, and cross-role relevance. No entry reports unmeasured demand.

### Task 3: Write and storyboard the promo

**Files:**
- Create: `marketing/videos/promo/script.md`
- Create: `marketing/videos/promo/storyboard.md`

**Interfaces:**
- Consumes: Task 1 readiness report, Task 2 series map, Stedra first-party product documentation.
- Produces: a timed voiceover/on-screen script and shot-by-shot capture plan for `marketing/videos/exports/promo.mp4`.

- [ ] **Step 1: Draft the voiceover and on-screen copy**

Write a 75–90 second script that opens on a recognizable software-delivery problem, names the AI Software Factory promise, demonstrates a human decision and inspectable work, then ends with one verified-or-pending CTA. Keep claims within Stedra’s documented behavior.

- [ ] **Step 2: Storyboard the proof**

For each shot, specify approximate time, exact narration/on-screen text, required Stedra screen, transition, and whether it needs a live recording or title card. Make the human review/inspection visible, not merely narrated.

- [ ] **Step 3: Review against product sources**

Check product statements against `https://mfgaspar.github.io/stedra/docs/software-factory/`, `https://mfgaspar.github.io/stedra/docs/app/`, and the relevant guide. Remove any suggestion that model output is automatically correct, tested, or ready to release.

**Check:** Read the voiceover aloud with a timer; it must land between 75 and 90 seconds. A reviewer can identify the hook, Stedra proof, human decision, and CTA from the script/storyboard without guessing.

### Task 4: Write episodes 1–3

**Files:**
- Create: `marketing/videos/series/episode-01-ai-software-factory.md`
- Create: `marketing/videos/series/episode-02-project-intention.md`
- Create: `marketing/videos/series/episode-03-features-and-bugs.md`

**Interfaces:**
- Consumes: Task 1 readiness report, Task 2 series map, Stedra first-party docs.
- Produces: a voiceover-ready script and storyboard for each lesson, including source references and capture notes.

- [ ] **Step 1: Write episode 1**

Explain AI Software Factory and human-in-the-loop in practical terms; show Stedra as one concrete approach, with explicit boundaries around review and verification.

- [ ] **Step 2: Write episode 2**

Show how project intention and reusable guidance inform later work; do not present Intention Foundation as a workflow run or a substitute for feature requirements.

- [ ] **Step 3: Write episode 3**

Follow a feature or bug from request clarification through spec/plan and into a reviewable run; explain workflows only as repeatable steps that help make execution visible.

- [ ] **Step 4: Apply the episode review checks**

For each script, verify the learning outcome, search question, first-use terminology definitions, relevance to all three roles, human decision point, first-party citations, and an appropriate next episode/CTA.

**Check:** Each script can be understood without watching another episode, uses the running example consistently, and does not teach workflow authoring. Record a target length of 4–7 minutes per episode.

### Task 5: Write episodes 4–7

**Files:**
- Create: `marketing/videos/series/episode-04-status-and-attention.md`
- Create: `marketing/videos/series/episode-05-choosing-what-proceeds.md`
- Create: `marketing/videos/series/episode-06-inspecting-execution.md`
- Create: `marketing/videos/series/episode-07-setup-and-configuration.md`

**Interfaces:**
- Consumes: Task 1 readiness report, Task 2 series map, Task 4’s running-example and script conventions, Stedra first-party docs.
- Produces: a voiceover-ready script and storyboard for each lesson.

- [ ] **Step 1: Write episode 4**

Explain status, “Needs attention,” running and waiting work, and what signals need a person’s action.

- [ ] **Step 2: Write episode 5**

Show how people make decisions across competing items. Do not claim Stedra automatically prioritizes work.

- [ ] **Step 3: Write episode 6**

Inspect step status/logs, changed files, and reported usage. Clearly distinguish execution evidence from actual test results, code review, and release readiness.

- [ ] **Step 4: Write episode 7**

Only after the operating model is clear, show agent connection, project setup, and first configuration choices; avoid an exhaustive settings tour.

- [ ] **Step 5: Apply the episode review checks**

For each script, verify the learning outcome, search question, first-use terminology definitions, relevance to all three roles, human decision point, first-party citations, and an appropriate next episode/CTA.

**Check:** Each script can be understood without watching another episode, preserves the shared series order, uses a target length of 4–7 minutes, and makes no unverified claims.

### Task 6: Capture source footage and narration

**Files:**
- Create: `marketing/videos/raw/` (local-only, ignored)
- Create: `marketing/videos/production/capture-log.md`

**Interfaces:**
- Consumes: Task 1 `GO`, Task 3–5 approved scripts/storyboards, approved voice source.
- Produces: named source clips and narration used by Tasks 7–8; capture log records which scenes each clip supports and any demo-data caveat.

- [ ] **Step 1: Capture the shared example**

Record the exact approved screens and actions from the available Stedra demo, following the storyboards. Keep cursor movement deliberate and allow enough time to read statuses and review evidence.

- [ ] **Step 2: Record narration**

Use the voice source approved in Task 1. Record clean takes matched to the scripts; do not add unapproved synthetic narration.

- [ ] **Step 3: Record a capture manifest**

Write clip filenames, scene mappings, resolution/frame rate, audio source, demo-data status, and any retakes in `marketing/videos/production/capture-log.md`.

- [ ] **Step 4: Review privacy and evidence**

Watch every raw clip once; confirm no credentials/private data are visible and no placeholder data is framed as live proof. Replace invalid clips before editing.

**Check:** Every storyboard scene has a valid source clip or an explicitly planned title card; the capture log contains no secrets and documents whether each shown result is illustrative or actual.

### Task 7: Edit and validate the promo

**Files:**
- Create: `marketing/videos/exports/promo.mp4`
- Create: `marketing/videos/exports/promo.srt`
- Create: `marketing/videos/exports/promo-thumbnail.png`

**Interfaces:**
- Consumes: approved promo script/storyboard, Task 6 source media.
- Produces: the YouTube-ready promo package.

- [ ] **Step 1: Assemble the edit**

Edit to the approved sequence and script. Add restrained titles, legible labels, and music only if a licensed/approved source is available.

- [ ] **Step 2: Create captions and thumbnail**

Create accurate SRT captions synchronized to narration and a 16:9 thumbnail using approved Stedra branding.

- [ ] **Step 3: Export the master**

Export a 16:9, 1920×1080 MP4. Preserve readable UI text and intelligible narration.

- [ ] **Step 4: Inspect the export**

Play the entire file at normal speed. If `ffprobe` is available, verify dimensions with `ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=s=x:p=0 marketing/videos/exports/promo.mp4`; expected output is `1920x1080`. Check captions, narration, pacing, branding, factual claims, and final CTA.

**Check:** Runtime is 75–90 seconds; export plays from beginning to end; captions match the narration; the CTA destination is verified or clearly withheld pending verification.

### Task 8: Edit and validate the training series

**Files:**
- Create: `marketing/videos/exports/series/episode-01.mp4` through `episode-07.mp4`
- Create: matching `.srt` caption files
- Create: matching `episode-01-thumbnail.png` through `episode-07-thumbnail.png`

**Interfaces:**
- Consumes: approved episode scripts/storyboards, Task 6 source media.
- Produces: seven YouTube-ready lesson packages in the sequence from Task 2.

- [ ] **Step 1: Assemble each episode**

Follow its storyboard and preserve the agreed learning outcome. Add an opening title and concise ending/next step; do not add a separate role track.

- [ ] **Step 2: Create captions and thumbnails**

Synchronize accurate captions with narration. Use a consistent, accessible thumbnail system that differentiates episode titles without promising unsupported outcomes.

- [ ] **Step 3: Export all episodes**

Export each lesson as 16:9, 1920×1080 MP4. Keep each target runtime between 4 and 7 minutes unless the final approved script genuinely needs a shorter explanation.

- [ ] **Step 4: Review the full sequence**

Play each export; check SRT timing, audio clarity, UI legibility, cross-episode continuity, source accuracy, role relevance, and workflow boundaries.

**Check:** All seven episodes play, have matching captions/thumbnails, follow the intended order, and pass the Review Focus checks. If `ffprobe` is available, verify every export is `1920x1080`.

### Task 9: Prepare the YouTube release package

**Files:**
- Create: `marketing/videos/release/youtube-package.md`
- Create: `marketing/videos/release/measurement-checklist.md`

**Interfaces:**
- Consumes: final exports, captions, thumbnails, verified CTA, series guide, audience research note.
- Produces: upload-ready titles/descriptions, episode order, links, and a lightweight measurement checklist; does not publish or change website analytics.

- [ ] **Step 1: Write metadata**

Prepare distinct, accurate titles and descriptions around each episode’s search question. Link the promo to the series and the series to the verified Stedra next step. Do not claim a keyword is popular or high-volume based on autocomplete.

- [ ] **Step 2: Check every destination**

Open all URLs in the metadata. Confirm the viewer can reach the intended public demo, quickstart, or GitHub page without unavailable credentials or a broken route.

- [ ] **Step 3: Define post-publication observations**

List available YouTube impressions, click-through rate, retention, and CTA activity as observations, not guaranteed adoption measures. Record that no search-volume baseline or numeric success target was established.

- [ ] **Step 4: Complete the upload checklist**

Pair each video with its correct thumbnail and SRT, confirm title/order/description/CTA, and note that the user must review and publish from their YouTube account.

**Check:** The release package covers the promo and all seven episodes, every public link works, and publishing remains a user-controlled action.
