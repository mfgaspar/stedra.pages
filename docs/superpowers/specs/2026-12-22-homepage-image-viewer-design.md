# Homepage image viewer design

## Intent

Clicking the homepage's FIG. 02 screenshot should show the full-size image without navigating away, so visitors can close it and return to the same place.

## Goals and constraints

- Reuse the documentation image viewer's dialog, dismissal, and focus-return behavior.
- Keep the screenshot's original link as a fallback when JavaScript is unavailable.
- Leave documentation screenshot behavior and unrelated homepage content unchanged.

## Approaches

- **Reuse the existing viewer (chosen):** extend the shared viewer to handle FIG. 02 and make its dialog available on the homepage. This keeps interaction behavior consistent without duplicating the viewer.
- **Build a homepage-only viewer:** isolates the markup but duplicates existing behavior and styling.

## Implementation call

Use the existing viewer's close button, Escape and backdrop dismissal, and return focus to the image link after closing.
