# Benefit Card Spacing and Headlines

## Intent

Make the six benefit cards feel evenly spaced and easier to scan. The screenshot shows inconsistent card heights; the card faces currently size themselves from their own content, including the hidden “Why this helps” text.

## Goals

- Give benefit cards consistent outer dimensions and aligned “Why this helps” controls.
- Increase the benefit-card headlines to make the individual benefits more prominent.
- Preserve readable copy and avoid clipping when cards wrap at narrower widths.

## Non-goals

- Do not rewrite benefit copy, change the flip interaction, or redesign other homepage sections.
- Do not enlarge the section heading; it already has strong visual prominence.

## Approaches

- **A — Emphasize card headlines (selected):** Keep the section heading at its current size, enlarge each benefit headline, and make the card faces share a content-safe frame so variable hidden back-face copy does not produce uneven cards.
- **B — Emphasize the section heading:** Increase “What you get with Stedra” while leaving the card headlines unchanged. This adds little hierarchy because the section heading is already about 50px while card headlines are about 19px.

The user selected A in the visual comparison. Use the existing two-column desktop grid and single-column mobile layout, and keep front/back content and controls inside the card frame without overflow.

## Constraints

- Preserve the current dark visual treatment, responsive breakpoints, and keyboard, pointer, and touch flip behavior.
- Keep the six card contents and accessible hidden-face state unchanged.
- Validate the result at desktop and mobile widths, including cards with the longest back-face copy.
