# Render Mermaid in All Guides Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Render all Mermaid code fences as local SVGs throughout the documentation site.

**Architecture:** Reuse the existing Python build-time renderer and pinned Mermaid CLI. Remove its guide allowlist so every guide uses the same rendering, validation, asset, caption, and alt-text behavior.

**Tech Stack:** Python 3.12, `markdown-it-py`, Mermaid CLI, `unittest`.

**Spec:** [2026-12-23-render-mermaid-in-all-guides-design.md](../specs/2026-12-23-render-mermaid-in-all-guides-design.md)

## Global Constraints

- Keep published pages self-contained and render Mermaid to SVG at build time.
- Render Mermaid fences in every guide and retain the existing heading-based alt text and captions.
- Preserve normal code fences and fail the build clearly if a Mermaid diagram cannot be rendered.
- Do not redesign diagrams or change unrelated documentation rendering.
- Publish generated files only to `mfgaspar/stedra`'s `pages` branch, after tests and build pass; never publish them to either repository's `main` branch.

## Review Focus

- **A Mermaid fence in a guide outside the former allowlist** must produce a local SVG and rendered figure; pin this in `test_mermaid_diagrams_render_in_guides_without_special_configuration`.
- **Ordinary fenced code** must remain code; retain the existing fenced-code assertion in `test_markdown_preserves_sections_and_rewrites_project_links`.
- **Invalid Mermaid syntax** must still report the source guide and heading; retain the existing renderer-error test and ensure the generalized path does not bypass it.
- **The complete site build** must include the generated documentation assets before publishing; verify with the documented `build_pages.py` command.

---

### Task 1: Render Mermaid fences across all documentation guides

**Files:**
- Modify: `scripts/build_docs.py` — remove the renderer's guide allowlist gate.
- Test: `tests/test_docs.py` — replace the old unsupported-guide fallback expectation with a renderer regression test.
- Modify: `README.md` — update the build description to say Mermaid diagrams across the documentation guides are rendered locally.
- Publish: generated static site to the root of `mfgaspar/stedra`'s `pages` branch after validation.

**Interfaces:**
- Consumes: `render_mermaid_diagrams(markdown: str, guide: Guide, output: Path) -> dict[str, tuple[str, str, str]]`.
- Produces: the existing renderer returns each Mermaid source mapped to a relative local SVG path, alt text, and heading caption for any guide containing Mermaid fences.

- [ ] **Step 1: Add a regression test for a guide outside the former allowlist**

Update the old unsupported-guide fallback test so it creates a secure-environment guide with a Mermaid fence, patches the Mermaid CLI invocation to write a valid SVG, and asserts `render_mermaid_diagrams` returns a local `.svg` mapping and writes the asset. Pass that mapping to `render_guide` and assert the resulting figure references the local SVG rather than showing Mermaid source or a GitHub fallback link.

- [ ] **Step 2: Run the focused test and confirm it fails**

Run: `python -m unittest discover -s tests -p test_docs.py`

Expected: the new regression test fails because the guide is currently excluded by `MERMAID_RENDER_GUIDES`.

- [ ] **Step 3: Generalize the existing renderer**

In `scripts/build_docs.py`, remove the early return for guides outside `MERMAID_RENDER_GUIDES` and remove that now-unused allowlist. Keep Mermaid fence parsing, SVG naming, renderer error handling, heading fallback text, and return shape unchanged.

- [ ] **Step 4: Update the documentation build description**

In `README.md`, replace the statement that only the How Stedra works and Desktop and web app guides render Mermaid with a statement that Mermaid diagrams in documentation guides are rendered to local SVGs during the build.

- [ ] **Step 5: Run tests and build the full site**

Run: `python -m unittest discover -s tests`

Expected: all tests pass, including the generalized-guide regression and existing Mermaid syntax-error coverage.

Run: `python scripts/build_pages.py --base-url https://mfgaspar.github.io/stedra/ --output _site --docs-source .upstream --docs-ref "$(git -C .upstream rev-parse HEAD)"`

Expected: the complete static site builds successfully and includes local SVG assets for Mermaid fences in all guides.

- [ ] **Step 6: Publish and verify the Pages deployment**

Publish only the generated `_site` contents to the root of `mfgaspar/stedra`'s `pages` branch without force-pushing or rewriting history. Verify the branch contains the new artifact and the GitHub Pages deployment completes.
