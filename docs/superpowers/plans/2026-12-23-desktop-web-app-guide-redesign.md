# Desktop and web app guide redesign Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Restructure the Desktop and web app guide into a clear orientation and complete visual reference, with locally rendered diagrams and relevant existing screenshots.

**Architecture:** Edit the canonical `docs/app.md` in an isolated Stedra worktree based on `origin/main`. In the website repository, extend the existing Mermaid and screenshot rendering configuration and its tests; then build the guide from that worktree to verify content, links, screenshots, and diagrams together.

**Tech Stack:** Markdown, Python 3.12, `unittest`, `markdown-it-py`, pinned Mermaid CLI, static HTML/SVG/WebP build.

**Spec:** `docs/superpowers/specs/2026-12-23-desktop-web-app-guide-redesign-design.md`

## Global Constraints

- The canonical guide source is `mfgaspar/stedra/docs/app.md`; use `origin/main` as the source baseline.
- Create an isolated Stedra worktree from `origin/main`; leave the existing local `main` and its three unpublished commits untouched.
- The website worktree has unrelated changes; preserve and integrate them without resetting, rebasing, or overwriting.
- Reuse existing screenshots under `docs/assets/stedra/` and the website's responsive image/caption pipeline.
- Render app-guide Mermaid diagrams to local SVG assets with useful alt text; do not add a runtime diagram service.
- Preserve exact routes, supported behavior, limitations, security distinctions, setup guidance, testing notes, and sample-data caveats.
- Do not change the Stedra app implementation or publish either repository.

## Review Focus

- **Diagram rendering failure:** invalid Mermaid or a missing renderer must fail explicitly with the guide and heading; test the app-guide renderer error path in Task 1.
- **Section-heading drift:** screenshot placement must stay with its intended heading after the guide is reorganized; test placement ordering in Task 2.
- **Missing screenshot assets:** a configured image that is absent must fail the build rather than silently disappear; test the app screenshot mapping error in Task 2.
- **Accessible visual output:** each figure must retain useful alt text, a caption, responsive variants, and a full-size link; assert these in Task 2.
- **Content preservation:** the rebuilt app guide and search index must retain representative advanced behavior and limitations from the source; verify these in Task 3.

---

### Task 1: Enable locally rendered diagrams for the app guide

**Files:**
- Modify: `scripts/build_docs.py`
- Test: `tests/test_docs.py`

**Interfaces:**
- Consumes: `Guide`, `render_mermaid_diagrams(markdown, guide, output)`, and `render_guide(..., diagrams=...)`.
- Produces: the `app` guide is eligible for local Mermaid rendering; `MERMAID_ALT_TEXT` contains descriptive text for the two selected app-diagram headings.

- [x] **Step 1: Add a focused app-guide Mermaid rendering test**

Add `test_app_guide_mermaid_diagrams_render_with_heading_specific_alt_text` in `tests/test_docs.py`. Pass Markdown with headings `How the app connects` and `From work item to review` and Mermaid blocks to `render_mermaid_diagrams`. Mock the Mermaid subprocess to write a valid SVG and return success. Assert both blocks receive local `docs/assets/diagrams/app-*.svg` paths, heading-specific alt text, and captions; also assert nonzero renderer exit raises a `ValueError` naming `docs/app.md` and the affected heading.

- [x] **Step 2: Run the focused test and confirm it fails**

Run: `python -m unittest discover -s tests -p test_docs.py`

Expected: the app guide has no rendered diagrams because it is not in `MERMAID_RENDER_GUIDES`.

- [x] **Step 3: Enable app-guide rendering**

In `scripts/build_docs.py`, add `"app"` to `MERMAID_RENDER_GUIDES` and add these `MERMAID_ALT_TEXT` entries:

- `("app", "How the app connects")`: web and Electron clients connect to the Stedra server, which works with project repositories, workflows, and coding-agent execution.
- `("app", "From work item to review")`: users connect a server, create or import work, follow a run, answer configured gates, and inspect changes and traceability.

Keep deterministic SVG naming and existing renderer failure behavior.

- [x] **Step 4: Run documentation tests**

Run: `python -m unittest discover -s tests -p test_docs.py`

Expected: PASS, including app diagram rendering and explicit renderer-error assertions.

### Task 2: Reorganize the upstream guide and place existing screenshots

**Files:**
- Modify: `docs/app.md` in the isolated Stedra worktree based on `origin/main`
- Modify: `scripts/build_docs.py`
- Modify: `README.md`
- Test: `tests/test_docs.py`

**Interfaces:**
- Consumes: Task 1's app-guide diagram renderer and alt-text mapping.
- Produces: an app guide with an orientation, two Mermaid diagrams, readable chapters, and configured screenshot placements that the site builder can render.

- [x] **Step 1: Create an isolated Stedra worktree from `origin/main`**

Use the `superpowers:using-git-worktrees` skill at execution time. Fetch `origin/main` first, then create an isolated worktree at that exact revision. Do not switch, reset, or rebase the existing local `main`.

- [x] **Step 2: Add tests for app screenshot placement and missing assets**

In `tests/test_docs.py`, render an app-guide fixture with the configured headings and dummy `Picture` entries. Assert each selected figure follows its own section text and precedes the next heading, includes its descriptive alt text and caption, and links to the local original. Add a missing-image case asserting the builder raises a `ValueError` naming the source guide and missing path.

- [x] **Step 3: Run the focused test and confirm the new app placements fail**

Run: `python -m unittest discover -s tests -p test_docs.py`

Expected: FAIL for the newly selected app screenshot placements before their definitions and mappings are added.

- [x] **Step 4: Restructure `docs/app.md` without dropping reference details**

In the isolated Stedra worktree, replace the dense opening screen table with:

1. A short purpose and client/server explanation.
2. A Mermaid client/server boundary diagram and a Mermaid work-item lifecycle diagram.
3. A compact linked orientation to the main tasks.
4. Screen- and task-oriented chapters that retain all current routes, behaviors, setup commands, authentication details, mobile differences, roles, limitations, testing instructions, design-system guidance, and gate-review details.

Keep platform markers paired and in place. Use existing screenshots for Connect, Projects/queue, creating or importing work, Foundation, run details/review, and Workflows where they clarify the section. Do not invent capabilities, hide reference material in unsupported HTML, or describe seeded demo data as production data.
Preserve the existing `servers-and-sign-in`, `gate-review`, `testing`, and `design-system` heading IDs so existing deep links continue to work.

- [x] **Step 5: Add screenshot definitions and heading placements**

Add metadata for the existing `projects.png` and `new-work-item.png` assets, and update `GUIDE_SCREENSHOTS["app"]` to use these section mappings:

| Section heading ID | Screenshot |
| --- | --- |
| `servers-and-sign-in` | `connect` |
| `projects-and-dashboard` | `projects` |
| `new-work-item` | `new-work-item` |
| `backlog-import` | `upstream-import` |
| `intention-and-foundation` | `intention-foundation` |
| `run-details` | `run-details` |
| `gate-review` | `review-gate` |
| `workflows` | `workflows` |

Keep the existing responsive variants, image viewer, full-size source link, and caption pipeline unchanged.

- [x] **Step 6: Update the website maintenance documentation**

In `README.md`, update the build description to say Mermaid diagrams in both the How Stedra works and Desktop and web app guides are rendered to local SVG assets; retain the statement that the published site has no runtime diagram-service dependency.

- [x] **Step 7: Run focused documentation tests**

Run: `python -m unittest discover -s tests -p test_docs.py`

Expected: PASS, including figure order, accessible output, and explicit missing-asset failure.

### Task 3: Build and verify the integrated guide

**Files:**
- Verify: upstream `docs/app.md` in the isolated Stedra worktree
- Verify: generated `docs/app/index.html`, `docs/search-index.js`, and diagram SVGs in a new build output directory

**Interfaces:**
- Consumes: Task 1's Mermaid support and Task 2's guide structure and screenshot placements.
- Produces: a complete static documentation build from the selected upstream revision.

- [x] **Step 1: Run the full website test suite**

Run: `python -m unittest discover -s tests`

Expected: PASS.

- [x] **Step 2: Build the site against the isolated upstream worktree**

Run from the website repository, using a new, empty output directory and the exact `origin/main`-based worktree:

```sh
python scripts/build_pages.py \
  --base-url https://example.github.io/stedra/ \
  --output /tmp/stedra-guide-redesign-build \
  --docs-source <isolated-stedra-worktree> \
  --docs-ref "$(git -C <isolated-stedra-worktree> rev-parse HEAD)"
```

Expected: build succeeds and generates the guide and diagrams without external runtime dependencies.

- [x] **Step 3: Verify the generated app guide**

Check `docs/app/index.html` and `docs/search-index.js` in the build output. Confirm both diagrams have useful alt text and captions; selected screenshots have captions, responsive image variants, and full-size links; routes and heading links resolve; and representative advanced guidance, sample-data warnings, and not-built limitations remain in the page and search index.

- [x] **Step 4: Check only the task's changed files**

Run `git diff --check` in each repository and inspect the targeted changes. Confirm the pre-existing local Stedra `main` worktree, its untracked file, and unrelated website changes remain untouched. Do not publish, push, or commit as part of this task.
