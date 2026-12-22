# Homepage Messaging Refresh

## Intent

Lead with the user's role in directing agent work, then show how Stedra makes that work reviewable, traceable, and cost-aware. Engineering leaders are the first audience; the ordered benefits should also answer developers' needs for verified output, reusable project guidance, and agent choice.

## Goals

- Use the lead: **“You set the direction and the gates. Agents do the work in between.”**
- Present the six supplied benefits as compact, numbered cards in their existing order.
- Keep the page a single, straightforward experience, with responsive cards and the existing getting-started links.
- Retain per-step harness/model choice as proof of agent flexibility, rather than the primary message.
- Correctly explain the boundaries of human gates and run-cost limits.

## Non-goals

- Add audience tabs or separate leader/developer routes.
- Publish survey statistics before their original sources are verified.
- Change workflow behavior, approval defaults, or supported engines.
- Change image-viewer behavior or other unrelated homepage work.

## Approaches

- **One page with six numbered cards (selected):** uses the supplied lead and ranking, keeps the experience simple, and lets both audiences find their proof points without a mode switch. The user selected the compact-card layout in the browser mockup.
- **Separate leader and developer paths:** more tailored, but adds navigation and duplicates content on a page intended to stay simple.
- **Keep the current workflow-led page and add the six points as prose:** least structural change, but does not make the supplied positioning hierarchy visible.

## Selected design

Replace the top-level message and add a compact six-card proof section after the supported-engine strip and before the existing four-step workflow section. Keep the four workflow stages and all later app, quickstart, and FAQ sections. Number benefit cards 01–06 in the supplied order; preserve their sequence across desktop, tablet, and mobile layouts. The first four cards address control, verified work, traceability, and feature cost; the final two address project guidance and five-engine choice. Include per-step harness/model selection under agent choice.

Use precise scope in the copy:

- Say that **configured** gates pause for a decision; do not imply every run waits for approval.
- Scope the spec-check and Critical/High human-review claim to the primary built-in feature workflows, whose review stage checks the implementation against the spec, plan, and tasks and pauses at a human gate for Critical or High findings. Custom workflows may differ.
- Say that feature cost is reported and that `max_cost_usd` enforcement is supported for Claude Code and GitHub Copilot, not every engine.
- Describe the audit trail and step trace in terms of recorded gate decisions, steps, and changed files; the audit trail can be filtered by person to identify decision-makers.
- Do not say Stedra never pushes: workflows with a `pull-request` step can push a feature branch and open or reuse a PR when GitHub is configured.

Keep current SEO metadata aligned with the new lead and verified capabilities. Do not include the Stack Overflow or Retool figures until their original survey sources have been checked.

## Constraints

- Keep website source, documentation, build scripts, and tests in `mfgaspar/stedra.pages` `main`.
- Publish only generated static files to the root of `mfgaspar/stedra` `pages`; do not force-push or add source files there.
- Preserve the current static-site build and responsive/accessibility conventions.
