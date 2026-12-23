# Benefit card flip interaction

## Intent

Let visitors scan each benefit and reveal its supporting explanation without expanding the card or using a perspective-based 3D rotation.

## Goals

- Keep all six benefit headings, short descriptions, detailed explanations, and their order.
- Keep front/back faces, but transition between them with a subtle 2D fade and slight vertical lift; do not rotate the card in 3D or expand it vertically.
- On desktop, flip on hover or keyboard focus. Let click/tap toggle the state.
- Remove green from the benefit cards and use neutral white/gray accents.
- Preserve the section's dark background and responsive grid.

## Non-goals and anti-goals

- Do not rewrite the benefit copy or change the section position.
- Do not use accordion-style expansion or retain the green positive accent.
- Do not make hover the only way to access the back face.

## Constraints

- The hidden face must not be announced as visible to assistive technology; the flip control must expose its expanded state.
- Keyboard users must be able to reach and operate each card.
- Respect `prefers-reduced-motion` while preserving the front/back state change.

## Approaches

- **2D fade with slight lift (chosen):** keep the two faces and explicit control, crossfade them with a small vertical offset, and remove all perspective/rotation. It preserves the concise two-sided interaction without the dated, distracting spin.
- **Sideways slide:** move the back face across the card in two dimensions. It avoids perspective but draws more attention to the motion than the supporting copy.
- **3D rotateY:** rejected because the rotation does not feel good to the user.

## Implementation decisions

- Retain the six-card editorial grid, existing content, ordering, and dark section.
- Use the existing accessible card content but replace each disclosure with front/back faces and an explicit, keyboard-operable flip control.
- Label the control "Why this helps" on the front and "Back to overview" on the reverse.
- Use neutral white/gray borders, numbers, and labels instead of the green `--term-positive` and amber `--term-attention` treatments.
- On desktop, hovering or focusing a card reveals the back; clicking/tapping toggles the card state. The back face returns to the front through the same control.
- Keep cards in a stable footprint during the reveal. Use a subtle opacity transition and slight vertical offset; disable the transition when reduced motion is preferred.

## Left to the builder

Choose the smallest markup and event-handling change that satisfies the behaviors above, and add focused tests for keyboard/touch state, accessible state exposure, and reduced motion.
