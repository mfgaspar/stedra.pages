# Render Mermaid diagrams in all guides

## Intent

Render Mermaid code fences as diagrams throughout the documentation site, including the secure-environment guide, instead of displaying Mermaid source to readers.

## Goals and constraints

- Reuse the existing build-time Mermaid-to-SVG renderer so published pages remain self-contained and work without a runtime diagram service.
- Render Mermaid fences in every guide and retain the existing heading-based alt text and captions.
- Preserve normal code fences and fail the build clearly if a Mermaid diagram cannot be rendered.
- Do not redesign diagrams or change unrelated documentation rendering.

## Approaches

- **Build-time rendering for all guides (selected):** remove the guide allowlist around the existing renderer. This fixes the reported diagram and applies consistently while preserving offline SVG output.
- **Browser-side rendering:** render Mermaid on page load. This adds a runtime dependency and makes rendering depend on client-side execution, so it does not fit the existing static-site behavior.
- **Enable one guide:** add the secure-environment guide to the allowlist. This is smaller but leaves Mermaid fences in other guides unrendered, contrary to the requested scope.

## Implementation and release

Add a focused regression test proving a Mermaid fence in a previously unsupported guide becomes a local SVG. Run the documentation tests and build before publishing the generated site to `mfgaspar/stedra`'s `pages` branch; do not publish generated files to either repository's `main` branch.
