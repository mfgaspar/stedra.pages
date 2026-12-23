# External Links in New Tabs Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make external web links on the homepage and generated documentation open in a new tab.

**Architecture:** A small shared browser script scans anchors after parsing and sets safe new-tab attributes only on external HTTP(S) URLs. Load it from the homepage and docs template so the same rule applies to hand-written and generated links.

**Tech Stack:** Vanilla JavaScript, HTML, Node.js built-in test runner.

**Spec:** `docs/superpowers/specs/2026-12-23-external-links-new-tab-design.md`

## Global Constraints

- Apply to HTTP(S) links whose origin differs from the current page.
- Internal links remain unchanged.
- Do not change link destinations, add visual indicators, or change non-web links such as `mailto:`.
- The behavior is provided by JavaScript; if scripts are unavailable, links retain their normal same-tab behavior.

## Review Focus

- External HTTP(S) links receive both new-tab and safe `rel` attributes — test external HTTPS and HTTP links.
- Same-origin absolute and relative links remain untouched — test both forms.
- Non-web URLs are not treated as external web links — test `mailto:` and fragment-only links.
- Both page types load the shared script — test the homepage and generated-doc template references.

---

### Task 1: Apply external-link behavior to site pages

**Files:**
- Create: `external-links.js`
- Modify: `index.html`
- Modify: `scripts/docs_page.html`
- Test: `tests/test_external_links.js`

**Interfaces:**
- Consumes: Browser `document`, `location`, and `URL`.
- Produces: A shared script that sets `target="_blank"` and adds `noopener` and `noreferrer` to external HTTP(S) anchors.

- [x] **Step 1: Write the failing behavior tests**

Create `tests/test_external_links.js` using `node:test`, `node:assert/strict`, and `node:vm`. Run `external-links.js` in a VM with a mock document whose anchors expose `href`, `target`, and a `relList.add` implementation. Assert that external HTTP and HTTPS links get `_blank`, `noopener`, and `noreferrer`; same-origin absolute and relative links remain unchanged; and `mailto:` and fragment-only links remain unchanged. Also assert that `index.html` and `scripts/docs_page.html` load the script at their respective root-relative paths.

- [x] **Step 2: Run the test to verify it fails**

Run: `node --test tests/test_external_links.js`
Expected: FAIL because the shared script and its page references do not exist.

- [x] **Step 3: Implement the shared script and load it from both page types**

In `external-links.js`, inspect all `a[href]` elements, resolve each URL against `location.href`, and skip non-HTTP(S) protocols and same-origin destinations. For remaining anchors, set `target` to `_blank` and use `relList.add("noopener", "noreferrer")` so existing `rel` values are preserved. Load `./external-links.js` from `index.html` and `$root/external-links.js` from `scripts/docs_page.html`, using `defer`.

- [x] **Step 4: Run focused tests**

Run: `node --test tests/test_external_links.js`
Expected: PASS for URL behavior and both script references.

Run: `python3 -m unittest discover -s tests -p 'test_pages.py' && python3 -m unittest discover -s tests -p 'test_homepage_messaging.py'`
Expected: Both existing focused suites PASS.

- [ ] **Step 5: Commit the focused changes**

Stage only `external-links.js`, `index.html`, `scripts/docs_page.html`, and `tests/test_external_links.js`; do not include unrelated worktree changes.
