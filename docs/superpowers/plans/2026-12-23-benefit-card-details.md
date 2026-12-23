# Benefit-card details Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Expand the six “What you get with Stedra” cards on hover, keyboard focus, and touch activation, with balanced single-harness comparisons and a friendlier mint accent.

**Architecture:** Keep the existing six-card homepage structure and short summaries. Add native `<details>/<summary>` disclosures per card; `site.js` opens them for mouse/pen hover and keyboard-visible focus while native summary activation handles touch and keyboard toggling. CSS changes only the card rules from red to the existing `--term-positive` mint.

**Tech Stack:** Static HTML, CSS, browser JavaScript, Python `unittest`.

**Spec:** `docs/superpowers/specs/2026-12-23-benefit-card-details-design.md`

## Global Constraints

- Keep all six existing cards and their order.
- Use the existing `--term-positive` mint for benefit-card rules; leave the global `--accent` unchanged.
- Do not imply that one coding agent or harness cannot support these capabilities.
- Keep detailed disclosures operable without hover and avoid horizontal overflow at mobile widths.
- Add no dependencies.

## Review Focus

- Touch devices can toggle a disclosure without hover pre-opening it — verify on a touch-sized browser viewport.
- Keyboard users can reveal and toggle details, and moving focus away closes hover/focus-only detail — verify using Tab and Enter.
- Mouse users can reveal and dismiss details without leaving one open accidentally — verify pointer enter/leave and summary activation.
- Cost and review copy does not overstate engine support or production readiness — pin exact qualified copy in the homepage content test.
- Narrow layouts do not overflow when details open — verify `document.documentElement.scrollWidth <= clientWidth` at 390px.

---

### Task 1: Add accessible benefit details

**Files:**
- Modify: `index.html` — preserve each short summary and add one native disclosure with a specific “Why this helps” explanation to each of the six cards.
- Modify: `styles.css` — style disclosure controls and details, change only `.benefit-card` top rules to `var(--term-positive)`, and preserve the existing grid at desktop and mobile breakpoints.
- Modify: `site.js` — open a card disclosure on mouse/pen pointer entry and keyboard-visible focus; close hover/focus-only disclosures on leave/blur; let native `<summary>` activation toggle them for keyboard and touch. Ignore touch `pointerenter` so a tap does not pre-open and then immediately close.
- Test: `tests/test_homepage_messaging.py` — assert six cards each contain one native disclosure, the “Why this helps” summary, and the intended qualified content.

**Interfaces:**
- Consumes: Existing `.benefit-card` list items, the `--term-positive` token, deferred `site.js`, and `HomepageMessagingTests`.
- Produces: Six `<details class="benefit-details">` disclosures, each with `<summary>Why this helps</summary>` and a unique concise paragraph; hover/focus/touch behavior using native `details.open`.

- [ ] **Step 1: Write the failing disclosure-content test**

Add `test_benefit_cards_include_accessible_details` to `tests/test_homepage_messaging.py`. Parse the six `.benefit-card` blocks from `self.benefits` and assert each contains exactly one `<details class="benefit-details">`, the native summary `Why this helps`, and detail copy covering its card topic: configured review gates; spec/plan/task checks and qualified review findings; run traces and audit decisions; reported cost with Claude Code/Copilot-only run limits; reusable project guidance; and per-step engine/model choice. Assert wording does not claim a single harness is incapable of those functions.

- [ ] **Step 2: Run the focused test and confirm it fails**

Run: `./.venv/bin/python -m unittest tests.test_homepage_messaging.HomepageMessagingTests.test_benefit_cards_include_accessible_details`

Expected: FAIL because the six cards do not yet contain native disclosures.

- [ ] **Step 3: Add the disclosures and interaction**

Keep the existing six headings and short introductory paragraphs. Add concise supporting detail that contrasts an integrated, reusable workflow with a typical focused single-harness session without claiming exclusivity. Qualify reported cost and engine-specific limits. Add `<details class="benefit-details"><summary>Why this helps</summary>…</details>` inside each card. In `site.js`, attach per-card `pointerenter`/`pointerleave` and `focusin`/`focusout` handlers; auto-open only for mouse/pen hover and `:focus-visible`, and close when neither applies. Do not prevent native summary click or keyboard behavior.

- [ ] **Step 4: Style the mint rule and open disclosures**

In `styles.css`, set only `.benefit-card`'s top border to `var(--term-positive)`. Style the summary as an obvious, focusable disclosure control, show expanded copy only while its native details element is open, and keep text wrapping within the existing grid at desktop and mobile widths.

- [ ] **Step 5: Run the focused test and then all website tests**

Run: `./.venv/bin/python -m unittest tests.test_homepage_messaging`

Expected: PASS.

Run: `./.venv/bin/python -m unittest discover -s tests`

Expected: PASS.

- [ ] **Step 6: Verify browser interaction and responsive layout**

Open the homepage and verify mouse hover reveals and pointer leave dismisses a card; Tab focus reveals it; Enter/Space toggles the native summary; a touch-sized viewport can tap to expand/collapse; and opening details at 390px does not increase document width beyond the viewport.

- [ ] **Step 7: Commit the task**

Stage only `index.html`, `styles.css`, `site.js`, and `tests/test_homepage_messaging.py`; do not include unrelated pre-existing worktree changes. Use a concise message such as `feat: expand homepage benefit cards`.
