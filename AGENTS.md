# Agent instructions

## Publishing the website

- Keep website source, documentation, build scripts, and tests in this repository's `main` branch.
- Publish the generated static website only to `https://github.com/mfgaspar/stedra` on its `pages` branch. Put the built files at the branch root; that branch must remain static-site-only.
- Do not publish generated files to this repository's `main` branch or to `mfgaspar/stedra`'s `main` branch. Do not force-push or rewrite the `pages` branch.
- Before publishing, run the site tests and build. After pushing, verify the `pages` branch contains the new artifact and the GitHub Pages deployment completes.

## Building the website

- Keep Mermaid’s Chromium `--no-sandbox` flag scoped to GitHub Actions. Don’t make it the local default.
