# Full-Size Screenshot Viewer

## Intent

Let readers inspect documentation screenshots at full size and return to the guide without losing their place. The current “Open full size” links navigate directly to raw image files, so the site cannot provide a close control.

## Goals

- Open full-size documentation screenshots in an in-page viewer.
- Provide a visible, keyboard-accessible Close button and support Escape.
- Return focus to the link that opened the viewer.
- Keep screenshots and captions usable when JavaScript is unavailable.

## Non-goals

- Add image zoom, panning, galleries, or new screenshot content.
- Change how non-screenshot images or external links behave.

## Approaches

- **In-page native dialog (selected):** Open the full-size image in a modal dialog. This keeps readers on the guide and provides a clear close affordance; the native dialog supplies modal semantics, while the viewer handles Escape dismissal explicitly.
- **Separate custom image page:** Build a dedicated viewer page with its own close navigation. This adds another page flow and more implementation without improving the reading experience.
- **Keep raw-image navigation:** No site-level close button can be added to a browser-managed raw image view, so this does not meet the request.

## Constraints and implementation

Use the existing static HTML/CSS/JavaScript build. Intercept the generated “Open full size” links for documentation screenshots and display the original image in a native `<dialog>` with a labeled Close button. Keep the existing href as a no-script fallback. Closing by button, Escape, or backdrop returns focus to the invoking link. Add focused renderer and browser-behavior checks, then rebuild the static site.

## Builder decisions

Keep the current thumbnail and caption layout. The modal displays the full-size image with its existing alternative text; it does not add additional image controls.
