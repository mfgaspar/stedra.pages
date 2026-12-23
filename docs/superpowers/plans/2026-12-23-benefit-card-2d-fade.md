# Benefit Card 2D Fade Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the benefit cards' 3D rotation with a subtle 2D fade and slight lift.

**Architecture:** Keep the current front/back card markup, content-driven footprint, stateful button, and hover/focus/click behavior. Remove perspective and rotation from the benefit CSS; transition face opacity and a small vertical offset instead, with no transition for reduced-motion users.

**Tech Stack:** Static CSS, Python `unittest`, vanilla JavaScript.

**Spec:** `docs/superpowers/specs/2026-12-23-benefit-card-flip-design.md`

## Global Constraints

- Keep front/back faces, but transition between them with a subtle 2D fade and slight vertical lift; do not rotate the card in 3D or expand it vertically.
- On desktop, flip on hover or keyboard focus. Let click/tap toggle the state.
- The hidden face must not be announced as visible to assistive technology; the flip control must expose its expanded state.
- Respect `prefers-reduced-motion` while preserving the front/back state change.
- Keep cards in a stable footprint and preserve their content-driven sizing.

## Review Focus

- No perspective or rotation remains on benefit-card rules — assert the benefit stylesheet block contains no `perspective` or `rotateY`.
- Both faces swap without changing card height — measure a card before and after the state change in the browser.
- Reduced-motion users can still read both faces without animation — emulate reduced motion and inspect both states.
- Existing keyboard and touch state behavior remains unchanged — rerun the focused JavaScript flip tests.

---

### Task 1: Replace 3D rotation with a 2D fade and lift

**Files:**
- Modify: `styles.css`
- Test: `tests/test_homepage_messaging.py`
- Test: `tests/test_benefit_cards.js`

**Interfaces:**
- Consumes: Existing `.benefit-card[data-flipped]` state, `.benefit-front` and `.benefit-back` faces, and `.benefit-flip` control.
- Produces: A 2D opacity and small `translateY` face transition; reduced-motion mode disables the transition while state still selects the visible face.

- [x] **Step 1: Add a regression assertion for 2D-only motion**

In `tests/test_homepage_messaging.py`, read `styles.css`, isolate the benefit-card rules, and assert they contain no `perspective` or `rotateY`, while retaining opacity/`translateY` face-state styling and a reduced-motion rule.

- [x] **Step 2: Run the assertion to verify it fails**

Run: `python3 -m unittest discover -s tests -p 'test_homepage_messaging.py'`
Expected: FAIL because the current benefit CSS still uses `perspective` and `rotateY`.

- [x] **Step 3: Replace 3D CSS in `styles.css`**

Remove perspective, `transform-style: preserve-3d`, `rotateY`, and backface visibility. Stack the faces in their existing grid area; fade opacity and move the incoming face by a small vertical offset. Keep the content-driven sizing, stable button position, rust edge, and active-state selectors. Under `prefers-reduced-motion: reduce`, remove transitions and offsets but continue switching face opacity.

- [x] **Step 4: Run focused automated tests**

Run: `python3 -m unittest discover -s tests -p 'test_homepage_messaging.py' && python3 -m unittest discover -s tests -p 'test_pages.py'`
Expected: PASS with no 3D motion and all benefit copy and section assertions intact.

Run: `node --test tests/test_benefit_cards.js`
Expected: PASS; hover, keyboard focus, click/tap state, and independent cards remain unchanged.

- [x] **Step 5: Verify motion and layout in the browser**

At desktop and 390px mobile widths, verify hover/focus and button toggle fade between faces without changing the card height or introducing horizontal overflow. With reduced motion emulated, verify the face changes immediately without a transition.

**Workspace note:** Do not commit; the shared worktree contains unrelated uncommitted changes.
