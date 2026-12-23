# External links open in a new tab

- **Intent:** Keep visitors on their current Stedra page when they follow a link to another site.
- **Scope:** Apply to HTTP(S) links whose origin differs from the current page, on both the homepage and generated documentation. Internal links remain unchanged.
- **Non-goals:** Do not change link destinations, add visual indicators, or change non-web links such as `mailto:`.
- **Constraint and tradeoff:** The behavior is provided by JavaScript; if scripts are unavailable, links retain their normal same-tab behavior.
- **Approaches:** Mark links in markup and in the documentation renderer for no-script behavior, or set external-link behavior in JavaScript. The latter is selected to centralize behavior and cover rendered links consistently.
- **Implementation:** Add a small shared script to the homepage and documentation template. It identifies external HTTP(S) anchors and sets them to open in a new tab with safe `rel` attributes; existing internal navigation is untouched.
- **Validation:** Test that external links receive the new-tab and safe-rel attributes while same-origin links do not, then run the focused site tests.
