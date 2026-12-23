# Homepage Image Viewer Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Open the homepage's FIG. 02 screenshot in the existing closeable image viewer instead of navigating to the raw PNG.

**Architecture:** Reuse the docs image-viewer dialog and JavaScript on the homepage. Move the viewer styles into the shared stylesheet and let the viewer find an image either inside the clicked link or in a documentation figure.

**Tech Stack:** Static HTML, CSS, JavaScript, Python `unittest`.

**Spec:** [2026-12-22-homepage-image-viewer-design.md](../specs/2026-12-22-homepage-image-viewer-design.md)

## Global Constraints

- Keep the screenshot's original link as a fallback when JavaScript is unavailable.
- Leave documentation screenshot behavior and unrelated homepage content unchanged.
- Reuse the documentation image viewer's dialog, dismissal, and focus-return behavior.

## Review Focus

- JavaScript unavailable: the original full-size screenshot link remains usable; assert the original `href` remains in the homepage markup.
- Homepage image activation: its nested image is used to populate the dialog; assert the link is marked for the viewer and retains the image.
- Dismissal and return: close button, Escape, and backdrop dismissal return to the same page and restore focus; verify in a browser.
- Documentation regression: existing documentation screenshot links still open in the same dialog; verify in a browser.

---

### Task 1: Connect the homepage screenshot to the shared viewer

**Files:**
- Modify: `index.html`
- Modify: `docs/image-viewer.js`
- Modify: `styles.css`
- Modify: `docs/docs.css`
- Create: `tests/test_pages.py`

**Interfaces:**
- Consumes: the existing `#image-viewer` dialog, `#image-viewer-image`, `.image-viewer-close`, and `a[data-image-viewer]` behavior.
- Produces: a homepage FIG. 02 link that opens the shared viewer and retains its direct-image `href` fallback.

- [ ] **Step 1: Add a failing homepage integration test** in `tests/test_pages.py`. Read `index.html` and assert the FIG. 02 link retains `href="./assets/project-queue.png"` and has `data-image-viewer`, and the page includes `./docs/image-viewer.js` and the existing dialog/close button.

- [ ] **Step 2: Run the test to verify it fails**

Run: `python3 -m unittest discover -s tests`
Expected: FAIL because the homepage has no image-viewer hook, script, or dialog.

- [ ] **Step 3: Reuse the shared viewer on the homepage**

Add the viewer marker to the screenshot link, load `./docs/image-viewer.js`, and add the shared dialog markup to `index.html`. Update `docs/image-viewer.js` to find an image nested in the clicked link as well as the existing image in a `.docs-figure`. Move the viewer style rules from `docs/docs.css` into `styles.css` so the same dialog is styled on both page types. Keep the existing close, Escape, backdrop, and focus-restoration behavior.

- [ ] **Step 4: Run the test suite**

Run: `python3 -m unittest discover -s tests`
Expected: PASS.

- [ ] **Step 5: Verify the interaction in a browser**

Click FIG. 02 and confirm the full-size image opens in an overlay, then close it using the button, Escape, and backdrop. Confirm each dismissal returns to the homepage at the prior position with focus restored to the image link. Also verify a documentation screenshot still opens and closes in the same viewer.
