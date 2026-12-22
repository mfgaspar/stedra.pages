# Full-Size Screenshot Viewer Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Let documentation readers view full-size screenshots in an in-page viewer with an obvious way to close it and return to reading.

**Architecture:** Keep generated screenshot links as direct-image fallbacks, and mark them for a small shared viewer script. A native `<dialog>` in the shared docs template displays the original image, styled by the existing docs stylesheet.

**Tech Stack:** Static HTML, CSS, JavaScript, Python `unittest`.

**Spec:** [2026-12-22-image-close-button-design.md](../specs/2026-12-22-image-close-button-design.md)

## Global Constraints

- Use the existing static HTML/CSS/JavaScript build.
- Keep the existing href as a no-script fallback.
- Closing by button, Escape, or backdrop returns focus to the invoking link.
- The modal displays the full-size image with its existing alternative text.

## Review Focus

- Escape must dismiss the native dialog and restore focus to the opening link; verify in the browser.
- The visible Close button must dismiss the viewer and restore focus; verify in the browser.
- Clicking the backdrop must dismiss the viewer without clicking the image itself; verify in the browser.
- With JavaScript disabled, the full-size link must still navigate to the original image; verify its generated href.
- The viewer must use the correct original image and alt text for each screenshot; verify the generated markup test and open two different screenshots in the browser.

---

### Task 1: Add an accessible full-size screenshot viewer

**Files:**
- Modify: `scripts/build_docs.py` — mark generated full-size links and copy the viewer script.
- Modify: `scripts/docs_page.html` — load the shared viewer script and add the dialog markup.
- Modify: `docs/docs.css` — style the dialog, image, backdrop, and visible close button.
- Create: `docs/image-viewer.js` — open and dismiss the dialog, retaining and restoring the opener.
- Test: `tests/test_docs.py` — verify the full-size fallback link, viewer marker, original image URL, and alt text.

**Interfaces:**
- Consumes: each generated screenshot link keeps its original `href` and adds `data-image-viewer`; the template dialog uses `#image-viewer`, its image uses `#image-viewer-image`, and its button uses `.image-viewer-close`.
- Produces: `docs/image-viewer.js` handles marked-link activation, populates the shared dialog, closes on button/Escape/backdrop, and returns focus to the invoking link.

- [x] **Step 1: Add a failing renderer assertion** in `tests/test_docs.py` that generated screenshot links contain `data-image-viewer`, retain the original-image `href`, and preserve the screenshot's alternative text.
- [x] **Step 2: Run the focused renderer test** with `.venv/bin/python -m unittest discover -s tests -p test_docs.py -v`; confirm it fails because the viewer marker is not present.
- [x] **Step 3: Implement the marked fallback link, shared dialog, viewer script, and responsive dialog styles** in the files listed above. Ensure the script ignores unrelated links, and focus returns to the opener after every dismissal path.
- [x] **Step 4: Run the focused renderer suite** with `.venv/bin/python -m unittest discover -s tests -p test_docs.py -v`; expect all tests to pass.
- [x] **Step 5: Rebuild the static site to a fresh output directory** using `scripts/build_pages.py` and the previously published Stedra docs revision. Verify the generated page contains the original image URL, alt text, dialog, and viewer script.
- [x] **Step 6: Verify browser behavior** on a generated screenshot guide: open two different full-size links; confirm correct image and alt text; close with the button, Escape, and backdrop in separate attempts; confirm focus returns to each opener. Confirm the original href works with JavaScript disabled.
