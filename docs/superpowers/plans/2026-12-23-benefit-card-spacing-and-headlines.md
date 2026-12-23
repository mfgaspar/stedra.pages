# Benefit Card Spacing and Headlines Implementation Plan

> **For agentic workers:** Follow the approved design in `docs/superpowers/specs/2026-12-23-benefit-card-spacing-and-headlines-design.md`. Keep the work limited to the card layout and typography.

**Goal:** Align each benefit card's visible frame and footer, and enlarge its headline.

**Architecture:** Keep the existing HTML and flip interaction. Use the existing grid row sizing to let cards share their row height, and make each card's inner face frame stretch to that height; increase the card headline to `1.45rem`.

**Tech Stack:** Static HTML/CSS, Python `unittest`, browser preview.

**Spec:** `docs/superpowers/specs/2026-12-23-benefit-card-spacing-and-headlines-design.md`

## Global Constraints

- Preserve the current dark visual treatment, responsive breakpoints, and keyboard, pointer, and touch flip behavior.
- Keep the six card contents and accessible hidden-face state unchanged.
- Use the existing two-column desktop grid and single-column mobile layout, and keep front/back content and controls inside the card frame without overflow.

## Review Focus

- A short front face beside a taller back face: the card frame and bottom control align with the taller card in its row.
- Long “Why this helps” copy: text remains readable and does not overlap the control.
- The larger headline wraps: it does not collide with the card number or description.
- Two-column layout around 900px: card content and borders remain within the viewport.
- Single-column layout at 390px: the card and flip control remain readable and usable without horizontal overflow.

---

### Task 1: Align benefit card faces and enlarge headlines

**Files:**
- Modify: `styles.css` — benefit grid, inner frame, and card headline rules.
- Test: existing homepage suite in `tests/test_homepage_messaging.py`.

**Interfaces:**
- Consumes: the existing `.benefit-grid`, `.benefit-card`, `.benefit-inner`, `.benefit-front`, `.benefit-back`, and `.benefit-flip` markup.
- Produces: card face borders stretched to their grid item height, aligned bottom controls, and `1.45rem` benefit headlines; no HTML or JavaScript interface changes.

- [x] **Step 1: Capture the current layout** from the supplied screenshot and inspect the existing CSS. Card borders and bottom controls did not consistently align within desktop grid rows.

- [x] **Step 2: Update the existing CSS** so `.benefit-inner` fills the stretched `.benefit-card` grid item and its shared front/back face frame fills the inner area. Keep the existing bottom padding for the absolute flip button. Set `.benefit-card h3` to `1.45rem`.

- [x] **Step 3: Run the homepage regression tests.**

  Run: `.venv/bin/python -m unittest discover -s tests -p test_homepage_messaging.py`

  Expected: all tests pass.

- [x] **Step 4: Verify layout in the browser** at 1440px, 900px, and 390px. At desktop widths, verify card face borders and controls align within each grid row; at all widths verify the longest back-face copy and larger headline do not overlap or overflow, and 390px has no horizontal scrolling.
