# Per-Step Harness and Model Spotlight

## Intent

Make it clear that a Stedra workflow can use different coding harnesses and models for different engine steps, so teams can choose the right tool for planning, implementation, and review.

## Goals

- Add a concise, dedicated homepage callout that spotlights per-step harness and model choice.
- Add a detailed YAML example to the imported workflow reference showing different engines and model overrides on planning, implementation, and review steps.
- Explain that a separate AI review or test-design step can use another engine, while actual test commands run as shell steps.

## Non-goals

- Change Stedra workflow execution, defaults, or supported engines.
- Imply that test commands run inside an AI harness or that every model works with every engine.
- Replace or expand the homepage's existing hero copy.

## Constraints

- Stedra calls harness adapters `engine` in workflow configuration; supported engines are `claude`, `copilot`, `cursor`, `codex`, and `antigravity`.
- `engine` and `model` may be configured at workflow, engine-step, or hook level; the most specific setting wins.
- Keep model examples illustrative and use model identifiers supported by their selected engine.
- Keep website source in `mfgaspar/stedra.pages` `main`; publish generated files only to `mfgaspar/stedra` `pages`.

## Approaches

- **Dedicated homepage callout plus a detailed workflow-reference example (selected):** gives the capability visible emphasis, then provides configuration detail where users need it.
- Hero-only copy plus a documentation example: shorter, but less of a spotlight and risks crowding the existing concise hero.
- Documentation-only example: precise, but users may not discover the capability.

## Selected design

- Add a short callout inside the homepage workflow section, after the four workflow stages and before the workflow-reference link. It should explain that planning, implementation, and review can use different harnesses and models.
- Expand the imported `docs/workflow-reference.md` “Engines and models” section with an example assigning separate engines and per-step models to `stedra-plan`, `stedra-implement`, and `stedra-review`.
- Include a separate shell test step in the example and state that it runs the project's test command outside the AI harness.
- Keep the prose concise on the homepage; put configuration precedence, model compatibility, and the fuller example in the workflow reference.
