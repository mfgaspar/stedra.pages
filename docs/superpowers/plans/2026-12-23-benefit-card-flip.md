# Benefit Card Flip Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace expanding benefit disclosures with accessible, neutral-colored flip cards that keep the six benefits readable and stable in the page layout.

**Architecture:** Keep the existing homepage section and six-card grid. Replace each `<details>` disclosure with front/back faces and a keyboard-operable toggle, synchronize flip state and accessibility attributes in `site.js`, and use CSS 3D transforms with a reduced-motion alternative.

**Tech Stack:** Static HTML, CSS, vanilla JavaScript, Node.js built-in test runner, Python `unittest`.

**Spec:** `docs/superpowers/specs/2026-12-23-benefit-card-flip-design.md`

## Global Constraints

- Keep all six benefit headings, short descriptions, detailed explanations, and their order.
- Use a true front-to-back card flip; do not expand the cards vertically.
- On desktop, flip on hover or keyboard focus. Let click/tap toggle the state.
- Remove green from the benefit cards and use neutral white/gray accents.
- Preserve the section's dark background and responsive grid.
- The hidden face must not be announced as visible to assistive technology; the flip control must expose its expanded state.
- Keyboard users must be able to reach and operate each card.
- Respect `prefers-reduced-motion` while preserving the front/back state change.

## Review Focus

- Hover and keyboard focus reveal the back without changing card footprint — exercise pointer and focus event transitions in the Node test.
- Touch tap toggles and persists the back until toggled again — exercise click twice without hover/focus in the Node test.
- The hidden face is excluded from assistive technology until flipped — assert `aria-hidden` and `aria-expanded` transitions in the Node test.
- One card's input must not flip other cards — exercise two independent mock cards in the Node test.
- Reduced-motion and responsive layouts remain usable — verify zero flip transition under reduced motion, two columns on desktop, and one column at 390px in the browser.

---

### Task 1: Replace benefit disclosures with flip cards

**Files:**
- Modify: `index.html`
- Modify: `site.js`
- Modify: `styles.css`
- Modify: `tests/test_homepage_messaging.py`
- Create: `tests/test_benefit_cards.js`

**Interfaces:**
- Consumes: Existing six `.benefit-card` entries and their front and supporting copy.
- Produces: Each card has `.benefit-front`, `.benefit-back`, and a `.benefit-flip` button with `aria-expanded` and `aria-controls`; the button label changes between “Why this helps” and “Back to overview”; state updates `data-flipped` and the inactive face's `aria-hidden`.

- [x] **Step 1: Write failing interaction and markup tests**

In `tests/test_benefit_cards.js`, execute `site.js` in a Node VM with two mock cards and assert: mouse pointer enter flips and pointer leave restores; keyboard-visible focus flips and focusout restores; touch-style click toggles and persists through pointerleave until a second click; the expanded and `aria-hidden` attributes track the visible face; and the two cards remain independent.

Update `tests/test_homepage_messaging.py::test_benefit_cards_include_accessible_details` to assert six cards retain all current detail copy, each has front/back faces and a `.benefit-flip` button controlling its back, and the old `<details class="benefit-details">` disclosure is absent.

- [x] **Step 2: Run focused tests to verify they fail**

Run: `node --test tests/test_benefit_cards.js`
Expected: FAIL because the current script has no flip-state controls.

Run: `python3 -m unittest discover -s tests -p 'test_homepage_messaging.py'`
Expected: FAIL because the homepage still uses native details disclosures.

- [x] **Step 3: Replace the six disclosure elements in `index.html`**

Keep the current headings, descriptions, detailed explanations, and order. Add a front face, back face, and button per card; set each button's `aria-controls` to its card's back-face ID and initialize `aria-expanded="false"`.

- [x] **Step 4: Implement independent flip state in `site.js`**

For each `.benefit-card`, handle mouse/pen pointer entry and leave, keyboard-visible focus in and out, and button clicks. Update `data-flipped`, the control's `aria-expanded`, and each face's `aria-hidden`; touch pointer entry must not auto-flip, and click-toggled state must persist until toggled again.

- [x] **Step 5: Style fixed-footprint 3D faces in `styles.css`**

Use a 180-degree 3D rotation for the back face, preserve the current two-column desktop and one-column mobile grid, and replace green and amber card accents with neutral white/gray. Add a `prefers-reduced-motion: reduce` rule that switches faces without rotation.

- [x] **Step 6: Run focused automated tests**

Run: `node --test tests/test_benefit_cards.js`
Expected: PASS for pointer, keyboard, touch, accessibility-state, and per-card isolation checks.

Run: `python3 -m unittest discover -s tests -p 'test_homepage_messaging.py'`
Expected: PASS with six card messages and existing section/content-order assertions intact.

- [x] **Step 7: Verify visual and reduced-motion behavior in the browser**

On the homepage, confirm hover/focus flips without vertical expansion, mouse leave restores the front unless clicked, touch/click toggles, and the close/back control works. At desktop width, confirm two columns; at 390px, confirm one column and no horizontal overflow. Emulate reduced motion and confirm the face changes without a rotation animation.

**Workspace note:** Do not commit; this shared worktree already contains unrelated uncommitted changes.
