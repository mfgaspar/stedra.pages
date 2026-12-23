# Desktop and web app guide redesign

## Intent

Make the Desktop and web app guide easier to understand and navigate without losing its value as a complete reference. The guide currently combines a very dense screen inventory with extensive behavior, setup, and implementation details; readers need a clearer mental model and visual landmarks.

## Goals

- Explain how the web and desktop clients relate to a Stedra server and where work runs.
- Give readers a short path through the app: connect, find or create work, follow a run, and review its result.
- Organize the existing screen and behavior descriptions into scannable sections with relevant screenshots.
- Preserve exact routes, supported behavior, limitations, security distinctions, and technical setup guidance.
- Keep diagrams and screenshots accessible, locally rendered, and consistent with the site's existing documentation conventions.

## Non-goals

- Change the Stedra app, its routes, APIs, or behavior.
- Remove advanced reference material or imply unfinished features are available.
- Capture new product footage or add live-service dependencies.
- Publish either repository or deploy the website as part of this documentation change.

## Anti-goals

- Do not turn the guide into marketing copy or replace precise guidance with vague summaries.
- Do not present seeded demo data as production data.
- Do not reproduce every implementation detail in diagrams or overload screenshots with decorative callouts.

## Constraints

- The canonical guide source is `mfgaspar/stedra/docs/app.md`; this site imports and renders that Markdown.
- The site builder in `mfgaspar/stedra.pages` currently renders Mermaid diagrams only for the software-factory guide and inserts app screenshots at configured section headings.
- Existing screenshots are available in the Stedra repository under `docs/assets/stedra/`; use those assets and the site's responsive image/caption pipeline.
- Both repositories have existing local work. The website worktree has unrelated changes, and the adjacent Stedra checkout is on a `main` branch that is three commits ahead and four behind its upstream, with an unrelated untracked file. Preserve these states; do not reset, rebase, or overwrite unrelated work. Isolate implementation changes from the current Stedra `main` worktree.
- Use `origin/main` as the Stedra source baseline, as confirmed by the user. Create an isolated worktree from that revision; leave the existing local `main` and its three unpublished commits untouched.

## Approaches

1. **Task-focused walkthrough:** reorder the guide into one first-use journey and move all screen details to a secondary reference. This gives new users the shortest path, but makes the many route-specific details harder to find and maintain.
2. **Screen-by-screen reference:** replace the dense table with individual screen chapters and screenshots. This matches the guide's breadth and improves scanning, but leaves the app's overall flow and client/server relationship implicit.
3. **Hybrid orientation and screen reference (selected):** introduce a concise client/server diagram and a typical-work lifecycle, then organize the complete reference into screen- and task-oriented chapters with screenshots. This fits the guide's dual job: explain the product to new readers while remaining useful to people looking up a specific behavior.

## Selected design

Open with a concise explanation of the shared React app, its web and Electron desktop clients, and the Stedra server they connect to. Add two focused Mermaid diagrams:

- A client/server boundary diagram showing browser and desktop clients connecting to a Stedra server, which coordinates project repositories, workflows, and coding-agent execution.
- A user-facing lifecycle diagram showing connect/select a project, create or import work, follow a run, respond at a configured gate, and inspect the resulting changes and trace.

Replace the long screen table with a short linked orientation and readable chapters. Keep the existing detailed behavior, but group it under the screen or task it describes. Preserve setup commands, server/sign-in requirements, mobile differences, permissions, testing, design-system notes, sample-data caveats, and the not-built list as explicit reference material.

Place existing screenshots beside the relevant chapters, with concise alt text and captions. Prioritize Connect, Projects/queue, creating or importing work, Foundation, run details/review, and Workflows where the current screenshot set supports them. Mark seeded data as illustrative. The site builder remains responsible for responsive image variants, full-size viewing, and captions.

Update the site builder to render Mermaid for the app guide and provide diagram alt text. Extend its screenshot definitions and section placements only for the existing images selected for this guide. Add focused documentation tests for rendered diagrams, accessible descriptions, and screenshot placement; leave the app implementation and unrelated site behavior unchanged.

## Builder decisions

- The user selected the upstream `origin/main` revision as the source baseline.
- Prefer the hybrid structure because this guide is both an introduction and a deep reference.
- Reuse existing product screenshots rather than creating replacements; exact placements and headings may be adjusted to fit the source document.
- Use Mermaid in the upstream Markdown and the existing local SVG-rendering pipeline; do not load a diagram service at runtime.
- Keep detailed behavior visible and searchable rather than hiding it in unsupported disclosure markup.
- Implement upstream content changes in an isolated branch/worktree, and update the website renderer/tests in the current website repository without disturbing its existing changes.

## Verification

- Run the focused documentation tests in the website repository.
- Build the site using the upstream Stedra checkout as the docs source.
- Confirm the app guide renders both diagrams with useful alt text, includes the selected screenshots with captions and full-size links, and retains the complete guide content.
- Do not publish or push either repository unless separately requested.
