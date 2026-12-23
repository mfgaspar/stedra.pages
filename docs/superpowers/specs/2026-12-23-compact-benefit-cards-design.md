# Compact benefit cards

## Intent

Make the six homepage benefit cards feel more modern, readable, and worth exploring, while removing the oversized empty space that currently dominates them.

## Goals

- Keep the existing six benefits, their order, and the established front/back flip interaction.
- Replace the 3D card rotation with the selected 2D fade and slight lift; no perspective or rotation.
- Apply direction B from the approved visual preview: a stronger hierarchy, compact signal-card treatment, and restrained rust accent from the site's existing `--accent`.
- Shorten the front copy and retain most supporting detail on the back, removing repetition without dropping product claims or their qualifications.
- Let each card's height follow its content instead of reserving a fixed 320px footprint and large empty action area.
- Preserve responsive layout, keyboard and touch operation, accessible face visibility, and reduced-motion behavior.

## Non-goals

- Do not change the benefit-section position, dark background, number of cards, or interaction model.
- Do not remove the supporting explanations or simplify claims by dropping limits and qualifiers.

## Approaches

- **B, compact signal cards with concise fronts and detailed backs (chosen):** tighten the front, retain most explanatory context on the back, and size each row to the content it contains. This keeps the cards inviting while preserving information for readers who flip them.
- **A, compact editorial cards with short payoffs:** shorten both faces to maximize scan speed, but it removes more of the explanatory detail the user wants retained.

## Constraints and interaction

- Keep flip state independent per card; desktop hover/focus and click/tap continue to work.
- Reveal the back with a subtle fade and slight vertical lift, not a 3D rotation or perspective.
- Keep accessible state attributes synchronized and the hidden face unavailable to assistive technology.
- When reduced motion is preferred, switch faces without rotation.
- Keep compact spacing on front and back; longer back copy may make a grid row taller, but no fixed blank footer or minimum card height should be reserved.

## Left to the builder

Write concise front descriptions and edit the back copy only to remove repetition. Keep all six product points and all factual scope and engine-support qualifiers intact. Use the site's existing warm rust accent sparingly and neutral colors for other card details.
