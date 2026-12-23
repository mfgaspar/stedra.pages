# Benefits Section Redesign Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Move “What you get with Stedra” after Quickstart and redesign it as an editorial two-column benefits section.

**Architecture:** Reorder the existing benefits section in the static homepage and restyle its current six-item list. Keep the content and dark section theme, use equal visual weight for every benefit, and stack the layout on narrow screens.

**Tech Stack:** Static HTML, CSS, Python `unittest`.

**Spec:** [2026-12-22-benefits-section-redesign-design.md](../specs/2026-12-22-benefits-section-redesign-design.md)

## Global Constraints

- Keep the section's dark visual treatment and all six benefit headings and descriptions.
- Preserve the existing benefit order and equal importance across the six items.
- Place the benefits section after the Quickstart section and before FAQ.
- Keep the layout readable on mobile.

## Review Focus

- Section placement: the full Quickstart section must precede benefits, and benefits must precede FAQ; pin with HTML order assertions.
- Existing benefit copy: all six current headings and scoped claims remain in their current order; retain and run the existing assertions.
- Existing workflow copy: the four workflow headings remain in their current order; retain and run the existing assertions.
- Desktop layout: at widths above 730px, the cards form a readable two-column editorial layout with no horizontal overflow; verify in a browser.
- Mobile layout: at 730px and below, cards stack in one column without horizontal overflow; verify in a browser.

---

### Task 1: Reorder and redesign the benefits section

**Files:**
- Modify: `index.html`
- Modify: `styles.css`
- Test: `tests/test_homepage_messaging.py`

**Interfaces:**
- Consumes: the existing `#benefits` section and its six `.benefit-card` items.
- Produces: the same six benefits, in the same order, after `#quickstart` and before the FAQ; a responsive two-column editorial layout on desktop and one column on mobile.

- [ ] **Step 1: Update the section-order test first** in `tests/test_homepage_messaging.py::test_benefit_cards_keep_order_and_workflow_stages`. Replace the assertion that benefits precedes workflow with assertions that `#workflow` precedes `#quickstart`, the closing `</section>` for Quickstart precedes `#benefits`, and the closing `</section>` for benefits precedes the FAQ heading `#faq-title`. Keep the existing assertions for benefit and workflow heading order and all six benefit cards.

- [ ] **Step 2: Run the focused test to confirm it fails**

Run: `.venv/bin/python -m unittest discover -s tests -p 'test_homepage_messaging.py'`
Expected: FAIL because benefits currently appears before Quickstart.

- [ ] **Step 3: Move and restyle the benefits section**

Move the existing `#benefits` section to immediately after `#quickstart` and before the FAQ in `index.html`. In `styles.css`, retain the dark section background and contrast colors; change `.benefit-grid` to two equal columns, remove the enclosing grid-box treatment, and style each benefit as an equally weighted editorial entry with a consistent restrained accent rule. Keep the existing one-column breakpoint at 730px.

- [ ] **Step 4: Run the homepage tests**

Run: `.venv/bin/python -m unittest discover -s tests -p 'test_homepage_messaging.py'`
Expected: PASS, including the updated section-order assertions and the existing content/order checks.

- [ ] **Step 5: Verify desktop and mobile presentation in a browser**

At a desktop width above 730px, confirm the section follows Quickstart, precedes FAQ, and presents six readable benefits in two columns. At a viewport of 390px wide, confirm they stack in one column with no horizontal overflow and maintain legible contrast.

**Workspace note:** Do not commit as part of this task; the shared worktree contains unrelated uncommitted changes.
