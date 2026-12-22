# Site-Wide OS Filter for Documentation

## Intent

Let readers choose their operating system so platform-specific instructions are easier to find, without removing shared guidance or the existing App/CLI choice.

## Goals

- Add an independent global operating-system selector with **All OS**, **Windows**, **macOS**, and **Linux**.
- Keep the selected OS independent of the existing **All / App (UI) / CLI** selector; apply both filters together.
- Keep unmarked shared guidance visible for every OS.
- Preserve OS selection across documentation navigation and search, and filter search matches to the selected OS.
- Keep all content visible without JavaScript.

## Non-goals

- Detect the reader's OS automatically.
- Hide entire guides based on OS; only explicitly marked content is filtered.
- Reorganize the Desktop and web app guide; that separate task follows the OS selector.

## Constraints

- The site imports most Markdown from `mfgaspar/stedra` `main`; OS metadata must live in those source documents so scheduled rebuilds retain it.
- Publishing still sends only generated static files to `mfgaspar/stedra` `pages`.
- Do not infer platform scope from words like “Windows” or from shell syntax; unmarked content is shared.

## Approaches

- **Explicit markers in source Markdown with renderer support (selected):** mark exact platform-specific blocks in the imported docs and have the site renderer emit OS metadata. This is precise at paragraph/code-block granularity and travels with the content.
- **Website-only mapping:** keep platform mappings in the website repository. This avoids changing upstream docs, but mappings can drift when the upstream headings or paragraphs change.

## Selected behavior

- Use paired source markers such as `<!-- docs-os:windows -->` and `<!-- /docs-os -->`. The opening marker accepts one or more of `windows`, `macos`, and `linux`; invalid, nested, or unclosed markers fail the docs build explicitly.
- Place markers around only OS-specific Markdown blocks. Unmarked material is shared. Annotate existing platform-dependent install commands, desktop packaging/icon notes, notifications, and any additional OS-specific instructions found in the docs.
- Render markers as `data-doc-os` scopes. **All OS** is the initial default and shows every scope; a selected OS shows shared scopes plus matching scopes.
- The OS and App/CLI controls are independent radio groups, side by side on desktop and stacked at the existing narrow-layout breakpoint. Preserve each selection independently in local storage and as `os=` / `view=` URL state across docs links.
- For each selector, a valid URL parameter takes precedence over its saved preference; otherwise use the saved value, then default to **All**. The two selectors resolve independently.
- Store shared and per-OS search text separately per heading. Search only the text visible for the selected OS, combine shared and matching text into at most one result per heading, and never excerpt another OS's hidden text.
- A direct link to a filtered section remains accessible, as it is with the existing App/CLI filter.
- If JavaScript is unavailable, show all documentation and leave source markers invisible.

## Builder decisions

- Use lowercase identifiers `windows`, `macos`, and `linux`; display labels as written above.
- Use a separate local-storage key for OS preference so existing App/CLI preferences are unaffected.
- Match existing App/CLI initialization: valid URL state wins, then saved preference, then **All**. Keep search results scoped to visible text at the block level.
- Keep the global guide navigation unchanged; all current guides contain shared information.
