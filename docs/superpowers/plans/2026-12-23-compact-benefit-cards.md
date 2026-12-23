# Compact Benefit Cards Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make the six benefit cards more inviting and content-sized, with concise front copy and detailed backs.

**Architecture:** Refine the existing homepage copy without changing its claims or qualifiers, then restyle the existing flip cards as compact signal cards using the site's rust accent. Preserve current flip state behavior and accessibility, changing only card content and presentation.

**Tech Stack:** Static HTML, CSS, vanilla JavaScript, Python `unittest`.

**Spec:** `docs/superpowers/specs/2026-12-23-compact-benefit-cards-design.md`

## Global Constraints

- Keep the existing six benefits, their order, and the established front/back flip interaction.
- Apply direction B from the approved visual preview: a stronger hierarchy, compact signal-card treatment, and restrained rust accent from the site's existing `--accent`.
- Shorten the front copy and retain most supporting detail on the back, removing repetition without dropping product claims or their qualifications.
- Let each card's height follow its content instead of reserving a fixed 320px footprint and large empty action area.
- Preserve responsive layout, keyboard and touch operation, accessible face visibility, and reduced-motion behavior.

## Review Focus

- Engine and workflow qualifications remain accurate on front or back — run claim-focused homepage messaging tests.
- Longest supporting backs size to text without clipped content or large blank action regions — inspect all six cards at desktop and mobile widths.
- The flip remains usable after the markup and CSS changes — re-run state tests and verify hover, focus, and click in the browser.
- Reduced-motion presentation remains functional — emulate reduced motion and verify both faces remain readable and switch without rotation.
- The rust accent is restrained and readable against the dark section — inspect the rendered cards for contrast and visual weight.

---

### Task 1: Tighten card copy and apply compact signal-card styling

**Files:**
- Modify: `index.html`
- Modify: `styles.css`
- Test: `tests/test_homepage_messaging.py`
- Test: `tests/test_benefit_cards.js`

**Interfaces:**
- Consumes: Six current `.benefit-card` records and the existing card flip controls.
- Produces: The same six claims and qualifications, with shorter front copy, supporting backs retaining most useful detail, a restrained rust edge, and content-driven stable flip sizing.

- [x] **Step 1: Strengthen copy-preservation assertions**

In `tests/test_homepage_messaging.py`, assert the six existing benefit headings remain ordered, and that each card retains its required factual qualifiers: gates are configured by the user; checks apply to primary built-in workflows; Critical or High findings pause for a human decision; audit records include steps, files, and gate decisions; enforcement applies to Claude Code and GitHub Copilot with availability varying by engine; project guidance is reusable; and engine/model choice remains per workflow step.

- [x] **Step 2: Run focused tests before editing**

Run: `python3 -m unittest discover -s tests -p 'test_homepage_messaging.py'`
Expected: PASS on current copy; the assertions establish the claims and qualifiers the rewrite must preserve.

- [x] **Step 3: Tighten front/back text in `index.html`**

Keep the six headings. Rewrite each front description as a short, skimmable benefit. Trim repeated setup language from each back while retaining its useful explanation and the exact claim qualifiers covered by the test.

- [x] **Step 4: Restyle `.benefit-card` faces in `styles.css`**

Remove the 320px minimum and reserved blank action area. Make the overlapping faces establish a stable card height from the greater of front/back content; keep compact insets, retain the current grid breakpoints, and apply a restrained `var(--accent)` edge with neutral text and borders. Do not alter hover/focus/touch or reduced-motion rules.

- [x] **Step 5: Run focused automated tests**

Run: `python3 -m unittest discover -s tests -p 'test_homepage_messaging.py' && python3 -m unittest discover -s tests -p 'test_pages.py'`
Expected: PASS with all six benefits, section order, and scope claims preserved.

Run: `node --test tests/test_benefit_cards.js`
Expected: PASS with hover, keyboard focus, click/tap toggle, and per-card isolation unchanged.

- [x] **Step 6: Verify compactness and readability in the browser**

At desktop and 390px mobile widths, inspect all six front and back faces. Confirm card height follows content, longer backs are not clipped, no large empty footer remains, two-column/one-column layouts remain intact, and no horizontal overflow appears. Emulate reduced motion and confirm both faces remain readable when flipped.

**Workspace note:** Do not commit; the shared worktree already contains unrelated uncommitted changes.
