# Per-Step Harness and Model Spotlight Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make Stedra's per-step harness and model flexibility easy to discover and show users how to configure it accurately.

**Architecture:** Add one concise callout to the homepage workflow section and a fuller YAML example to the imported workflow reference. Keep the existing workflow engine unchanged; build from public Stedra `main` and publish only the generated artifact to its static-only `pages` branch.

**Tech Stack:** Static HTML/CSS, imported Markdown, Python `unittest`, GitHub Pages.

**Spec:** [2026-12-22-step-level-harness-model-spotlight-design.md](../specs/2026-12-22-step-level-harness-model-spotlight-design.md)

## Global Constraints

- Stedra calls harness adapters `engine` in workflow configuration; supported engines are `claude`, `copilot`, `cursor`, `codex`, and `antigravity`.
- `engine` and `model` may be configured at workflow, engine-step, or hook level; the most specific setting wins.
- Keep model examples illustrative and use model identifiers supported by their selected engine.
- Explain that AI review or test-design steps may use another engine, while actual test commands run as shell steps.
- Keep website source in `mfgaspar/stedra.pages` `main`; publish generated files only to `mfgaspar/stedra` `pages`.
- Do not include the three local-only commits in the separate Stedra source checkout; edit imported docs from a clean checkout of public `main`.

## Review Focus

- A reader must understand that different engine steps can use different harnesses and models; verify the homepage callout and generated docs example in Task 1 and Task 2.
- The example must not imply that a shell test command uses an AI harness; verify the separate `run: npm test` step in Task 2.
- Model identifiers must be valid for their selected engines or clearly marked as values the reader must replace; inspect the example and generated page in Task 2.
- The callout must not duplicate the hero or break the workflow section at narrow widths; verify desktop and mobile layouts in Task 1.
- The docs link must land on the step-level example, while preserving the existing workflow reference; verify the link and destination in Task 1 and Task 2.

---

### Task 1: Add a concise homepage spotlight

**Files:**
- Modify: `index.html`
- Modify: `styles.css`
- Test: browser checks against the generated homepage

**Interfaces:**
- Consumes: the existing four-stage workflow section and the workflow-reference route `docs/workflow-reference/index.html#engines-and-models`.
- Produces: a compact, accessible callout headed **“Choose an engine for every step”**, with a link to the detailed configuration example.

- [ ] **Step 1: Add the callout** after the workflow stages and before the existing workflow-reference link. Explain that planning, implementation, and AI review/test-design can use different harnesses and models; state that actual test commands run as shell steps.
- [ ] **Step 2: Style the callout** in `styles.css` using the existing site colors, typography, and responsive patterns; do not alter the hero copy.
- [ ] **Step 3: Build and verify the homepage** at desktop and narrow widths. Confirm the callout is visible, does not overlap or crowd the workflow stages, and its link points to `docs/workflow-reference/index.html#engines-and-models`.

### Task 2: Add a detailed imported workflow example

**Files:**
- Modify: Stedra source repository `docs/workflow-reference.md`
- Test: generated workflow-reference page

**Interfaces:**
- Consumes: the existing “Engines and models” section and its documented workflow/step precedence.
- Produces: an example with `stedra-plan`, `stedra-implement`, and `stedra-review` on different engines, per-step model settings, and a separate shell test step.

- [ ] **Step 1: Extend “Engines and models”** with a YAML example assigning `claude` plus `claude-sonnet-5-5` to `stedra-plan`, `copilot` plus the documented `gpt-5` example to `stedra-implement`, and `codex` plus a clearly labeled replaceable Codex model value to `stedra-review`.
- [ ] **Step 2: Add a separate shell test step** such as `run: npm test` after the AI review step, and explain that this example command is replaced with the project's test command and runs outside the AI harness.
- [ ] **Step 3: Edit only `docs/workflow-reference.md`** in a clean checkout of the current public `mfgaspar/stedra` `main`; run `git diff --check`, then commit and push normally to `main` with the required co-author trailer.
- [ ] **Step 4: Refresh the clean `.upstream` checkout** to the just-pushed public `main` commit (`git -C .upstream pull --ff-only origin main`; if it is absent, clone as in `README.md`). Build a preview with `.venv/bin/python scripts/build_pages.py --base-url https://mfgaspar.github.io/stedra/ --output _site-harness-model-spotlight-preview --docs-source .upstream --docs-ref "$(git -C .upstream rev-parse HEAD)"`. Verify the page renders the example under “Engines and models” and its anchor matches the homepage link.

### Task 3: Publish and verify the updated site

**Files:**
- Modify: website repository `index.html`, `styles.css`, the approved design, and this plan
- Generate: static output from `scripts/build_pages.py`
- Publish: generated files only to `mfgaspar/stedra` branch `pages`

**Interfaces:**
- Consumes: passing site tests, the published source documentation change, and canonical base URL `https://mfgaspar.github.io/stedra/`.
- Produces: a static-only Pages artifact at the root of `mfgaspar/stedra` `pages`.

- [ ] **Step 1: Run the complete site tests** with `.venv/bin/python -m unittest discover -s tests -v`.
- [ ] **Step 2: Build to a second fresh output directory** with `.venv/bin/python scripts/build_pages.py --base-url https://mfgaspar.github.io/stedra/ --output _site-harness-model-spotlight-final --docs-source .upstream --docs-ref "$(git -C .upstream rev-parse HEAD)"`. Ensure `.upstream` is at the source commit from Task 2 and is not the local branch with unrelated commits.
- [ ] **Step 3: Verify the artifact** contains the callout, correct workflow-reference anchor, and the new example, with no source-only files.
- [ ] **Step 4: Commit and push only `index.html`, `styles.css`, the design, and this plan** to this repository's `main`; leave unrelated working-tree changes unstaged and include the required co-author trailer.
- [ ] **Step 5: Replace the inspected `pages` branch artifact** with the generated files at the root; preserve the branch as static-site-only and do not force-push.
- [ ] **Step 6: Commit and push the artifact** to `mfgaspar/stedra` `pages`.
- [ ] **Step 7: Verify** the remote branch contains the new artifact, the GitHub Pages build completes, and the live homepage callout and workflow example are available.
