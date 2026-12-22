# Site-Wide OS Filter Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a global OS selector that filters platform-specific documentation while preserving shared instructions and the existing App/CLI selector.

**Architecture:** Add explicit OS comment markers to the imported Stedra Markdown and convert them into OS-scoped HTML and search text in the website renderer. Add a second independent control whose state persists through documentation links and search; publish only the generated artifact to `mfgaspar/stedra`'s `pages` branch.

**Tech Stack:** Python 3, markdown-it-py, static HTML/CSS/JavaScript, Python `unittest`, GitHub Pages.

**Spec:** [2026-12-22-os-docs-filter-design.md](../specs/2026-12-22-os-docs-filter-design.md)

## Global Constraints

- The site imports most Markdown from `mfgaspar/stedra` `main`; OS metadata must live in those source documents so scheduled rebuilds retain it.
- Publishing still sends only generated static files to `mfgaspar/stedra` `pages`.
- Do not infer platform scope from words like “Windows” or from shell syntax; unmarked content is shared.
- If JavaScript is unavailable, show all documentation and leave source markers invisible.
- Do not include the three local-only commits currently ahead of `mfgaspar/stedra`'s public `main`; apply source-document markers on a clean checkout of the public branch.

## Review Focus

- A malformed, nested, or unknown OS marker must fail the build with an explicit error; pin this in the renderer tests in Task 1.
- An OS-specific block nested inside an App/CLI section must obey both filters, while unmarked shared text remains visible; pin this in browser checks in Task 2.
- A valid URL choice must override saved state independently for each selector; verify URL and local-storage precedence in Task 2.
- Search results and excerpts must not leak another OS's hidden text, and a mixed section must appear at most once; pin this in Task 2.
- With JavaScript disabled, every platform's content must remain readable and marker comments must not appear; verify the generated HTML in Task 3.

---

### Task 1: Add OS markers to source Markdown and the renderer

**Files:**
- Modify: website repository `scripts/build_docs.py`
- Modify: website repository `README.md` (document source marker maintenance)
- Test: website repository `tests/test_docs.py`
- Modify: Stedra source repository `README.md`, `docs/app.md`, and `docs/cli.md`

**Interfaces:**
- Consumes: paired standalone Markdown comments `<!-- docs-os:windows,macos -->` and `<!-- /docs-os -->`; identifiers are `windows`, `macos`, and `linux`.
- Produces: rendered `<div data-doc-os="windows macos">` scopes; search entries contain shared `text` and `os_text` keyed by OS, per heading.

- [ ] **Step 1: Add failing renderer tests** named `test_os_markers_render_scopes_and_search_text` and `test_os_markers_reject_invalid_blocks`. Assert one and multiple OS identifiers render as `data-doc-os`, shared text stays in `text`, marked text appears only in the relevant `os_text` entries, and nested, unclosed, unmatched-close, and unknown identifiers raise `ValueError`.
- [ ] **Step 2: Run the focused tests** with `.venv/bin/python -m unittest discover -s tests -p test_docs.py -v`; confirm the marker tests fail before implementation.
- [ ] **Step 3: Implement marker validation and token conversion** in `scripts/build_docs.py`. Convert comments to `data-doc-os` wrappers, keep unmarked content in shared search text, collect marked text by OS, and raise a clear `ValueError` for malformed markers.
- [ ] **Step 4: Add source markers** around only the verified OS-dependent install examples in `README.md`, packaging/icon guidance in `docs/app.md`, and notification guidance in `docs/cli.md`. Keep common instructions outside the markers; do not mark content based only on platform names or shell syntax.
- [ ] **Step 5: Run the focused renderer tests** again and confirm all cases pass.
- [ ] **Step 6: Document the marker convention** in the website repository `README.md`; commit it with the renderer and tests to this repository's `main`, staging only `README.md`, `scripts/build_docs.py`, and `tests/test_docs.py`.
- [ ] **Step 7: Commit and push only the source-document marker changes** to `mfgaspar/stedra` `main` from a clean checkout of its public `main`; do not include the three unrelated local-only commits.

### Task 2: Add the independent OS control and filter behavior

**Files:**
- Modify: `scripts/docs_page.html`
- Modify: `docs/docs-view.js`
- Modify: `docs/search.js`
- Modify: `docs/docs.css`
- Test: browser checks against the generated documentation site

**Interfaces:**
- Consumes: the `data-doc-os` scopes and `os_text` search-index fields from Task 1.
- Produces: a global `All OS / Windows / macOS / Linux` radio group; `docsView.matches(audience, operatingSystems)` applies both filters; `docsView.searchText(section)` returns only shared plus selected-OS text.

- [ ] **Step 1: Add the OS radio fieldset** to `scripts/docs_page.html` with values `all`, `windows`, `macos`, and `linux`; retain the App/CLI fieldset unchanged.
- [ ] **Step 2: Extend `docs/docs-view.js`** with an independent `os` query parameter and storage key. Resolve each selector in order: valid URL value, saved preference, then `all`. Apply audience and OS filters together; preserve both in internal links and search links; keep directly linked sections accessible.
- [ ] **Step 3: Update `docs/search.js`** to match against `docsView.searchText(section)`, preserve one result per heading, and use only visible shared/selected-OS text in excerpts.
- [ ] **Step 4: Style the two selectors side by side** in the desktop controls and stack them at the existing `860px` narrow-layout breakpoint.
- [ ] **Step 5: Run the full renderer suite** with `.venv/bin/python -m unittest discover -s tests -v`; expect all tests to pass.
- [ ] **Step 6: Verify in the browser** that App/CLI and OS filters compose independently, valid URL state overrides saved state, invalid URL state falls back to saved state, both selections follow docs links, direct links to filtered sections remain accessible, matching search excerpts exclude other OS text, and the OS controls stack on a narrow viewport.
- [ ] **Step 7: Commit the selector, state, search, and style changes** to this repository's `main`, staging only the four files listed for this task.

### Task 3: Build, publish, and verify

**Files:**
- Modify: `.github/workflows/pages.yml` (build and upload artifact without deploying this repository's Pages)
- Modify: website repository `README.md` (document publishing target)
- Generate: static site output from `scripts/build_pages.py`
- Publish: generated files only to `mfgaspar/stedra` branch `pages`

**Interfaces:**
- Consumes: passing tests, the marked source Markdown on `mfgaspar/stedra` `main`, and the selected canonical URL `https://mfgaspar.github.io/stedra/`.
- Produces: a Pages-only branch update with the generated artifact at the branch root.

- [ ] **Step 1: Update `.github/workflows/pages.yml`** so it tests/builds the website and uploads a verification artifact, but never deploys to this repository's Pages. Use `https://mfgaspar.github.io/stedra/` as its base URL.
- [ ] **Step 2: Update the publishing instructions** in the website repository `README.md` to specify the static-only `mfgaspar/stedra` `pages` branch.
- [ ] **Step 3: Run the complete site tests** with `.venv/bin/python -m unittest discover -s tests -v`.
- [ ] **Step 4: Build to a fresh output directory** using the updated public Stedra `main` checkout and its exact commit as `--docs-ref`: `.venv/bin/python scripts/build_pages.py --base-url https://mfgaspar.github.io/stedra/ --output _site --docs-source .upstream --docs-ref "$(git -C .upstream rev-parse HEAD)"`.
- [ ] **Step 5: Verify the artifact** contains the OS controls, parsed scopes, OS-aware search index, and no literal `docs-os` marker comments.
- [ ] **Step 6: Verify no-JavaScript behavior** in the browser: all OS-scoped content remains visible and marker comments are not visible.
- [ ] **Step 7: Replace the inspected `pages` branch artifact** with the generated files at the root; preserve the branch as static-site-only and do not force-push.
- [ ] **Step 8: Commit and push the artifact** to `mfgaspar/stedra` `pages`.
- [ ] **Step 9: Verify** the branch contains the new commit and artifact, the GitHub Pages build completes, and the live OS control and viewer assets return successfully.
