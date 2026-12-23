# Benefit-card details design

## Intent

Make “What you get with Stedra” explain concrete team benefits, not just list capabilities. Keep the six-card overview easy to scan, and reveal a practical comparison between Stedra's shared workflow and using one coding harness/agent for focused work.

## Goals and non-goals

- Give every existing benefit card a concise, specific expanded explanation grounded in documented Stedra behavior.
- Reveal details on pointer hover and keyboard focus, with an operable touch control; do not make hover the only way to read them.
- Replace only the benefit-card red top rules with the existing friendly mint/green `--term-positive` color. Keep the site's red brand accent elsewhere.
- Do not claim that a single agent or harness cannot support review gates, traceability, project context, cost reporting, or handoffs; contrast Stedra's integrated, reusable workflow with a typical focused single-harness session.
- Do not add or remove benefit cards, change the page structure, or introduce a new UI dependency.

## Approaches

1. **Hover/focus reveal with touch control — selected.** Preserve compact cards at rest; reveal their expanded text on hover or keyboard focus, and allow touch users to open it using the card's explicit control. This follows the requested interaction while providing non-hover access.
2. **Always-visible longer cards.** Makes all detail discoverable without interaction, but increases page length and weakens the quick scan.
3. **Explicit inline expand/collapse only.** Gives consistent behavior on every device, but does not deliver the requested hover reveal.

## Constraints and implementation calls

- Keep the present six benefits and their order. Expanded copy should explain practical outcomes and qualify engine-dependent capabilities, especially cost limits.
- Use the existing `--term-positive` mint accent for the top rules; do not change the global brand color.
- Hover is a visual shortcut only. Keyboard and touch users must be able to reveal and dismiss the same detail, with clear focus styling and exposed expanded/collapsed state.
- Preserve responsive behavior; expanded content must not cause horizontal overflow or obscure other cards.
- Add focused tests for the rendered benefit details and the accessible reveal control, then run the website tests.
