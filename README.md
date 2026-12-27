# Stedra website

This is the public-facing site and documentation for [Stedra](https://github.com/mfgaspar/stedra), not the Stedra application. The published site uses static HTML, CSS, local fonts, and JavaScript for clipboard, documentation search, and the example run on the homepage. It does not need a backend, API, or analytics service.

## Preview

```sh
git clone --depth 1 https://github.com/mfgaspar/stedra.git .upstream
npm ci
npm exec -- puppeteer browsers install chrome-headless-shell
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/build_pages.py --base-url https://example.github.io/stedra/ \
  --output _site --docs-source .upstream --docs-ref "$(git -C .upstream rev-parse HEAD)"
python3 -m http.server 8000 --bind 127.0.0.1 --directory _site
```

The build requires Node.js 22 and Python 3.12. `npm ci` installs the pinned Mermaid renderer; the Puppeteer command downloads its headless browser.

Open [localhost:8000](http://127.0.0.1:8000/). After building into `_site`, you can also open `_site/index.html` in a browser directly; links and search work in the file preview. Use a new output directory when rebuilding. Mermaid diagrams in documentation guides are rendered to local SVGs during the build; the published site does not load a diagram service at runtime. The product screenshots use seeded demo data, not a live service. The brand assets, fonts, and screenshots were sourced from the Stedra project; font licenses are in `assets/`.

## Publish on GitHub Pages

The workflow on this repository's `main` tests and builds the site, then uploads the static artifact for verification; it does not deploy this repository's Pages. Publish the generated files only to the root of `https://github.com/mfgaspar/stedra` on its `pages` branch. Keep that branch static-site-only, and use `https://mfgaspar.github.io/stedra/` as the build's base URL.

## Maintaining the docs

Edit the corresponding Markdown in the [Stedra project](https://github.com/mfgaspar/stedra), not the generated site. The Pages workflow pulls public `main` on each deploy and refreshes it weekly. Imported guides link to the source revision used to build them. You can point `--docs-source` and `--docs-ref` at a local Stedra checkout and commit to preview changes before pushing; its source links on GitHub will work after that commit is published. The guides most people read first are written for the website and live here: [install](docs/install.md), [first build](docs/first-build.md), [review and merge](docs/review.md), [demo](docs/demo.md), [coding agents](docs/coding-agents.md) and [troubleshooting](docs/troubleshooting.md). Keep each to one task, and send details to the reference. The Stedra README and contributor notes are not published; links to them go to the matching guide.

The site publishes an explicit catalogue of guides, their screenshots, and the OpenAPI definition. A choice appears only where each option changes the page. **All / App / CLI** filters the catalogue and search on the docs home, and the labeled sections of guides that have both kinds. **All / Windows / macOS / Linux** appears on guides with marked blocks. Unmarked guidance always stays, a note says what is hidden and offers **Show all**, and the sidebar always lists every guide, tagged App or CLI when it is for only one. In imported Stedra Markdown, wrap platform-specific blocks in paired `<!-- docs-os:windows,macos -->` and `<!-- /docs-os -->` comments; the opener accepts `windows`, `macos`, and `linux`, and invalid, nested, or unclosed markers fail the build. Both choices follow doc links in file previews and GitHub Pages and are remembered independently on GitHub Pages. Keep guide audiences and section labels in `scripts/build_docs.py`, and keep OS markers with the upstream content. Without JavaScript, the complete documentation is still visible and all links work. Search loads a static section index in the browser without sending queries to an external service.

The docs home leads with three steps: install, first build, then review and merge. Each guide can search the whole collection and has a collapsible **On this page** outline, which follows the section being read and opens its subsections on wide screens. Guides end with links to the previous and next one, code blocks have a **Copy** button, and a floating button returns to the top. **Browse guides** stays within reach on desktop and folds above the guide on small screens.

### Documentation screenshots

Lead each guide with what the reader wants to do, keep paragraphs short, and show a flow as a diagram and a screen as a screenshot. Write diagrams as ` ```mermaid ` blocks in the guide, keep them to about seven nodes, and add a description for each in `MERMAID_ALT_TEXT`. Mark the steps where a person decides with `classDef decide fill:#fbe9e3,stroke:#c13a17,color:#0e0e14`. In the walkthrough, screenshots outside `WALKTHROUGH_SCREENSHOTS` stay optional links. Add inline selections, captions, and placements in `scripts/build_docs.py`. Each figure has a concise alternative description, and a caption that explains what to look for. Selecting a screenshot, a diagram or a **View screenshot** link opens it in a viewer that zooms with its − and + buttons, the keyboard (`+`, `−`, `0`), the wheel with Ctrl or Command, a pinch, or a double-click, and moves by dragging. Close it with its button, Escape, or the backdrop. Without JavaScript, the picture links to the original file. The build makes responsive WebP variants for inline figures, reserves their aspect ratio, and lazy-loads them. The homepage screenshot is a copy of the upstream `docs/assets/stedra/project-queue.png`.

## Homepage design

The homepage's example run (`run-demo.js`) lets visitors place gates and approve them. It is an illustration and does not contact a server; without JavaScript it shows a run paused at one gate. The vermilion `--decide` color marks places where a person decides, such as gates and the app section. Use ink for agent work and ordinary actions.

`motion.js` reveals homepage and documentation content as it scrolls into view. Inside a guide it animates only section rules and pictures, so text never waits. Content is hidden beforehand only when the script runs and the visitor has not asked for reduced motion, so it is always readable otherwise. Hover effects are CSS only and never carry information.

## Search and AI discovery

- The product description and all guides are readable in plain HTML. Search engines do not need to run JavaScript to see the content. The build gives each page an absolute canonical URL, descriptive metadata and social tags, and adds it to the XML sitemap. The homepage and documentation pages use `assets/stedra_github_social_preview.png` for Open Graph and X/Twitter sharing; the homepage also has Schema.org software data.
- After launch, submit `<site URL>/sitemap.xml` in [Google Search Console](https://search.google.com/search-console/) and check the home page with URL Inspection. Google’s [AI search guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) recommends the same fundamentals as Search. Neither indexing nor inclusion in AI answers is guaranteed.
- `llms.txt` is an [optional documentation index](https://llmstxt.org/), not a ranking control or a crawler directive. The build adds absolute links to the same guides and OpenAPI definition as the site.
- On a host-root deployment, the build publishes `robots.txt` with the sitemap URL and no crawl exclusions. On a project URL such as `owner.github.io/stedra/`, [robots rules are controlled at `owner.github.io/robots.txt`](https://developers.google.com/search/docs/crawling/docs/robots-txt/create-robots-txt), not inside the project path. [OpenAI documents separate controls](https://developers.openai.com/api/docs/bots) for `OAI-SearchBot` (search) and `GPTBot` (model training).
