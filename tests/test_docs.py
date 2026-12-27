import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts.build_docs import (
    MERMAID_ALT_TEXT,
    ROOT,
    docs_filters,
    Diagram,
    GUIDE_SCREENSHOTS,
    GUIDES,
    SCREENSHOTS,
    Heading,
    SCREENSHOT_DIR,
    Guide,
    Picture,
    build_docs,
    guide_groups,
    guide_steps,
    outline,
    render_guide,
    render_mermaid_diagrams,
)


class DocumentationTests(unittest.TestCase):
    def test_generated_documentation_pages_include_social_preview_metadata(self):
        guide = next(guide for guide in GUIDES if guide.slug == "troubleshooting")
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "source"
            (source / "docs").mkdir(parents=True)
            (source / "docs/openapi.json").write_text("{}", encoding="utf-8")
            output = Path(temporary) / "site"
            output.mkdir()

            with (
                patch("scripts.build_docs.GUIDES", (guide,)),
                patch("scripts.build_docs.render_mermaid_diagrams", return_value={}),
                patch("scripts.build_docs.render_guide", return_value=("", [], [])),
            ):
                build_docs(source, "main", output, "https://example.test/stedra/")

            social_image = "https://example.test/stedra/assets/stedra_github_social_preview.png"
            for page_path in ("docs/index.html", guide.route + "index.html"):
                with self.subTest(page=page_path):
                    page = (output / page_path).read_text(encoding="utf-8").split("</head>", 1)[0]
                    self.assertIn(f'<meta property="og:image" content="{social_image}">', page)
                    self.assertIn(f'<meta name="twitter:image" content="{social_image}">', page)
                    self.assertIn('<meta property="og:image:width" content="1280">', page)
                    self.assertIn('<meta property="og:image:height" content="640">', page)
                    self.assertIn('<meta property="og:image:alt" content="Stedra social preview: reliable AI coding, human on the loop.">', page)
                    self.assertIn('<meta name="twitter:image:alt" content="Stedra social preview: reliable AI coding, human on the loop.">', page)

    def test_markdown_preserves_sections_and_rewrites_project_links(self):
        guide = Guide("Getting started", "install", "README.md", "Install", "Install Stedra.")
        rendered, headings, sections = render_guide(
            """# Stedra

## Quick start

[CLI](docs/cli.md#setup) and [repository file](misc.yml).

| Input | Value |
| --- | --- |
| Engine | Copilot |

```sh
sted init
```

## Quick start

<script>alert(1)</script>

## Engines & models
""",
            guide,
            {"docs/cli.md": "docs/cli/"},
            {},
            "release-1",
        )
        self.assertIn('href="../cli/index.html#setup"', rendered)
        self.assertIn('href="https://github.com/mfgaspar/stedra/blob/release-1/misc.yml"', rendered)
        self.assertIn("<table>", rendered)
        self.assertIn("sted init", rendered)
        self.assertNotIn("<script>", rendered)
        self.assertEqual([heading.id for heading in headings], ["quick-start", "quick-start-1", "engines--models"])
        self.assertEqual(sections[0]["url"], "install/index.html#quick-start")
        self.assertIn("Copilot", sections[0]["text"])

    def test_os_markers_render_scopes_and_search_text(self):
        guide = Guide("Getting started", "install", "README.md", "Install", "Install Stedra.")
        rendered, _, sections = render_guide(
            """# Install

## Setup

Shared prerequisite.

<!-- docs-os:windows -->

Windows setup command.

<!-- /docs-os -->

<!-- docs-os:macos,linux -->

Unix setup command.

<!-- /docs-os -->
""",
            guide, {}, {}, "main",
        )

        self.assertIn('<div data-doc-os="windows">', rendered)
        self.assertIn('<div data-doc-os="macos linux">', rendered)
        self.assertNotIn("<!-- docs-os:", rendered)
        self.assertNotIn('data-doc-os="windows" hidden', rendered)
        self.assertIn("Shared prerequisite.", sections[0]["text"])
        self.assertNotIn("Windows setup command.", sections[0]["text"])
        self.assertEqual(sections[0]["os_text"], {
            "windows": "Windows setup command.",
            "macos": "Unix setup command.",
            "linux": "Unix setup command.",
        })

    def test_os_markers_reject_invalid_blocks(self):
        guide = Guide("Getting started", "install", "README.md", "Install", "Install Stedra.")
        invalid_markdown = (
            "<!-- docs-os:plan9 -->\n\nUnknown.\n\n<!-- /docs-os -->",
            "<!-- docs-os:windows -->\n\n<!-- docs-os:linux -->\n\nNested.\n\n<!-- /docs-os -->",
            "<!-- docs-os:windows -->\n\nUnclosed.",
            "<!-- /docs-os -->\n\nUnmatched close.",
        )

        for markdown in invalid_markdown:
            with self.subTest(markdown=markdown):
                with self.assertRaisesRegex(ValueError, "docs-os"):
                    render_guide(markdown, guide, {}, {}, "main")

    def test_asset_links_are_copied_locally_and_images_have_alt_text(self):
        guide = Guide("Reference", "api", "docs/api.md", "HTTP API", "API endpoints.")
        rendered, _, sections = render_guide(
            "# HTTP API\n\n[OpenAPI](openapi.json)\n\n![Project queue](assets/example.png)\n",
            guide,
            {},
            {"docs/openapi.json": "docs/openapi.json", "docs/assets/example.png": "docs/assets/example.png"},
            "main",
        )
        self.assertIn('href="../openapi.json"', rendered)
        self.assertIn('src="../assets/example.png" alt="Project queue"', rendered)
        self.assertIn("Project queue", sections[0]["text"])
        self.assertEqual(sections[0]["url"], "api/index.html")

    def test_mermaid_diagram_uses_a_local_rendered_asset_when_available(self):
        guide = Guide("Guides", "software-factory", "docs/stedra.md", "How Stedra works", "Architecture.")
        diagram = "flowchart LR\n  Client --> Server\n"
        rendered, _, _ = render_guide(
            f"# Stedra\n\n## Architecture\n\nClients connect to the server.\n\n```mermaid\n{diagram}```\n",
            guide, {}, {}, "main",
            diagrams={
                diagram: Diagram(
                    "../assets/diagrams/system.svg",
                    "System map with clients, server, and workflow engine.",
                    "Architecture",
                ),
            },
        )
        self.assertIn('<figure class="docs-diagram">', rendered)
        self.assertIn(
            '<img src="../assets/diagrams/system.svg" '
            'alt="System map with clients, server, and workflow engine." loading="lazy" decoding="async">',
            rendered,
        )
        self.assertIn("<figcaption>Architecture</figcaption>", rendered)
        self.assertNotIn("View the rendered diagram on GitHub", rendered)

    def test_mermaid_diagrams_render_in_guides_without_special_configuration(self):
        guide = Guide("Operations", "secure-environment", "docs/secure-environment.md", "Secure environment", "Security.")
        diagram = "flowchart LR\n  A --> B\n"

        def render_svg(command, **_kwargs):
            output_path = Path(command[command.index("--output") + 1])
            output_path.write_text('<svg xmlns="http://www.w3.org/2000/svg"></svg>', encoding="utf-8")
            return subprocess.CompletedProcess(command, 0, stdout="", stderr="")

        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary)
            with patch("scripts.build_docs.subprocess.run", side_effect=render_svg):
                diagrams = render_mermaid_diagrams(f"## Architecture overview\n\n```mermaid\n{diagram}```\n", guide, output)

            self.assertIn(diagram, diagrams)
            asset, alt, caption = diagrams[diagram].src, diagrams[diagram].alt, diagrams[diagram].caption
            self.assertEqual(alt, "Architecture overview diagram")
            self.assertEqual(caption, "Architecture overview")
            self.assertTrue((output / "docs" / "assets" / "diagrams" / Path(asset).name).is_file())

            rendered, _, _ = render_guide(
                f"# Security\n\n## Architecture overview\n\n```mermaid\n{diagram}```\n",
                guide, {}, {}, "release-1", diagrams=diagrams,
            )

        self.assertIn('<figure class="docs-diagram">', rendered)
        self.assertIn('<img src="../assets/diagrams/secure-environment-', rendered)
        self.assertNotIn('<pre><code class="language-mermaid">', rendered)
        self.assertNotIn("View the rendered diagram on GitHub", rendered)

    def test_mermaid_uses_puppeteer_config_only_on_github_actions(self):
        guide = Guide("Getting started", "install", "README.md", "Install Stedra", "Install.")
        markdown = "## Install Stedra\n\n```mermaid\nflowchart LR\n  A --> B\n```\n"
        commands = []

        def render_svg(command, **_kwargs):
            commands.append(command)
            output_path = Path(command[command.index("--output") + 1])
            output_path.write_text('<svg xmlns="http://www.w3.org/2000/svg"></svg>', encoding="utf-8")
            return subprocess.CompletedProcess(command, 0, stdout="", stderr="")

        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary)
            with patch("scripts.build_docs.subprocess.run", side_effect=render_svg):
                with patch.dict("os.environ", {"GITHUB_ACTIONS": "true"}):
                    render_mermaid_diagrams(markdown, guide, output)

                github_command = commands[-1]
                config_option = github_command.index("--puppeteerConfigFile")
                config_path = Path(github_command[config_option + 1])
                self.assertEqual(config_path, Path(__file__).resolve().parents[1] / "scripts" / "puppeteer.json")
                self.assertEqual(json.loads(config_path.read_text(encoding="utf-8"))["args"], ["--no-sandbox"])

                with patch.dict("os.environ", {}, clear=True):
                    render_mermaid_diagrams(markdown, guide, output)

                self.assertNotIn("--puppeteerConfigFile", commands[-1])

    def test_diagrams_open_in_the_viewer(self):
        guide = Guide("Guides", "intention", "docs/intention.md", "Intention", "Plan.")
        diagram = "flowchart LR\n  A --> B\n"
        rendered, _, _ = render_guide(
            f"# Intention\n\n## Publishing\n\n```mermaid\n{diagram}```\n", guide, {}, {}, "main",
            diagrams={diagram: Diagram("../assets/diagrams/a.svg", "A leads to B.", "Publishing", 300, 80)},
        )
        self.assertIn(
            '<a href="../assets/diagrams/a.svg" data-image-viewer aria-label="Enlarge diagram: Publishing">', rendered
        )
        self.assertIn('alt="A leads to B." width="300" height="80"', rendered)

    def test_placed_screenshots_have_a_description_and_caption(self):
        for slug, sections in GUIDE_SCREENSHOTS.items():
            for name in sections.values():
                with self.subTest(guide=slug, screenshot=name):
                    self.assertTrue(SCREENSHOTS[name].alt and SCREENSHOTS[name].caption)

    def test_diagram_descriptions_name_a_guide_that_exists(self):
        titles = {guide.slug: guide.title for guide in GUIDES}
        for slug, heading in MERMAID_ALT_TEXT:
            with self.subTest(guide=slug, heading=heading):
                self.assertIn(slug, titles)
        for guide in (guide for guide in GUIDES if guide.site_owned):
            heading = guide.title
            for line in (ROOT / guide.source).read_text(encoding="utf-8").splitlines():
                if line.startswith("## ") or line.startswith("### "):
                    heading = line.lstrip("# ")
                elif line == "```mermaid":
                    self.assertIn((guide.slug, heading), MERMAID_ALT_TEXT)

    def test_filters_appear_only_where_each_choice_changes_the_page(self):
        guide = Guide("Getting started", "install", "README.md", "Install", "Install.")
        app = Heading("app", "App", 2, "app")
        cli = Heading("cli", "CLI", 2, "cli")
        shared = Heading("both", "Both", 2, "shared")
        self.assertIn('class="docs-view"', docs_filters("", [shared, app, cli], guide))
        self.assertEqual(docs_filters("", [shared, app], guide), "")
        self.assertEqual(docs_filters("", [cli], Guide("R", "cli", "c.md", "CLI", "C.", audience="cli")), "")
        self.assertIn('class="docs-os"', docs_filters('<div data-doc-os="macos">', [shared], guide))
        home = docs_filters(None, [], None)
        self.assertIn("Show guides for", home)
        self.assertNotIn('class="docs-os"', home)

    def test_sidebar_never_filters_its_guides(self):
        self.assertNotIn("data-doc-audience", guide_groups("docs/app/", cards=False))
        self.assertIn('data-doc-audience="cli"', guide_groups("docs/", cards=True))

    def test_outline_nests_subsections_under_their_section(self):
        guide = Guide("Reference", "cli", "docs/cli.md", "CLI", "Commands.", audience="cli")
        headings = [
            Heading("setup", "Setup", 2, "cli"), Heading("runs", "Runs", 2, "cli"),
            Heading("inputs", "Inputs", 3, "cli"), Heading("detail", "Detail", 4, "cli"),
        ]
        self.assertEqual(
            outline(headings, guide),
            '<li><a href="#setup">Setup</a></li>'
            '<li><a href="#runs">Runs</a><ul><li><a href="#inputs">Inputs</a></li></ul></li>',
        )

    def test_guides_link_to_the_previous_and_next_one(self):
        first, second, last = GUIDES[0], GUIDES[1], GUIDES[-1]
        self.assertNotIn('rel="prev"', guide_steps(first))
        self.assertIn(f'rel="next" href="../{second.slug}/index.html"', guide_steps(first))
        self.assertIn(f'rel="prev" href="../{first.slug}/index.html"', guide_steps(second))
        self.assertNotIn('rel="next"', guide_steps(last))

    def test_sidebar_and_catalogue_link_to_files_even_from_docs_home(self):
        for cards in (False, True):
            with self.subTest(cards=cards):
                self.assertIn('href="cli/index.html"', guide_groups("docs/", cards=cards))
                self.assertIn('href="../cli/index.html"', guide_groups("docs/app/", cards=cards))

    def test_screenshots_keep_alt_text_and_link_to_the_local_original(self):
        guide = Guide("Guides", "walkthrough", "docs/demo.md", "Walkthrough", "Explore Stedra.")
        name = f"{SCREENSHOT_DIR}/connect"
        path = f"{name}.png"
        picture = Picture(path, 1600, 1200, ((f"{name}-640.webp", 640),))
        rendered, _, _ = render_guide(
            "# Walkthrough\n\n![Connect to the demo server](assets/stedra/connect.png)\n",
            guide, {}, {path: path}, "main", pictures={path: picture},
        )
        self.assertIn('<figure class="docs-figure">', rendered)
        self.assertNotIn("<p><figure", rendered)
        self.assertIn('<figcaption><strong>Connect</strong>', rendered)
        self.assertIn('srcset="../assets/stedra/connect-640.webp 640w"', rendered)
        self.assertIn('alt="Connect to the demo server" width="1600" height="1200"', rendered)
        self.assertIn(
            'href="../assets/stedra/connect.png" data-image-viewer aria-label="Open full size: Connect"',
            rendered,
        )

    def test_project_files_link_to_the_page_that_covers_them(self):
        guide = Guide("Use Stedra", "app", "docs/app.md", "App", "Use the app.", audience="app")
        markdown = "# App\n\n[Install](../README.md#quick-start), [open](../app/README.md), [demo](../app/dev/README.md).\n"
        routes = {guide.source: guide.route for guide in GUIDES}
        rendered, _, _ = render_guide(markdown, guide, routes, {}, "main")
        self.assertIn('href="../install/index.html"', rendered)
        self.assertIn('href="../install/index.html#use-the-app"', rendered)
        self.assertIn('href="../demo/index.html"', rendered)

    def test_getting_started_stays_about_getting_started(self):
        first = [guide.slug for guide in GUIDES if guide.group == "Get started"]
        self.assertEqual(first, ["install", "first-build", "review", "demo", "software-factory"])
        for slug in ("install", "first-build", "demo", "review"):
            guide = next(guide for guide in GUIDES if guide.slug == slug)
            text = (ROOT / guide.source).read_text(encoding="utf-8")
            with self.subTest(guide=slug):
                self.assertTrue(guide.site_owned)
                self.assertLess(len(text.split()), 900)
        install = (ROOT / "docs/install.md").read_text(encoding="utf-8")
        self.assertNotIn("merge", install.lower())

    def test_in_context_screenshot_follows_the_section_text(self):
        guide = Guide("Guides", "intention", "docs/intention.md", "Foundation", "Write guidance.")
        path = f"{SCREENSHOT_DIR}/intention-foundation.png"
        picture = Picture(path, 1600, 1000, ())
        rendered, _, sections = render_guide(
            "# Foundation\n\n## Document guidance\n\nPick a preset.\n\n## Next\n\nContinue.",
            guide, {}, {path: path}, "main", pictures={path: picture},
        )
        self.assertLess(rendered.index("Pick a preset."), rendered.index("<figure"))
        self.assertLess(rendered.index("</figure>"), rendered.index('id="next"'))
        self.assertIn("use Workspace to inspect the guidance", sections[0]["text"])

    def test_screenshot_follows_the_steps_that_lead_to_it(self):
        guide = Guide("Guides", "intention", "docs/intention.md", "Foundation", "Write guidance.")
        path = f"{SCREENSHOT_DIR}/intention-foundation.png"
        for lead in ("Do this:\n\n", ""):
            with self.subTest(lead=lead):
                rendered, _, _ = render_guide(
                    f"# Foundation\n\n## Document guidance\n\n{lead}1. First.\n2. Last.\n\nAfterwards.\n",
                    guide, {}, {path: path}, "main", pictures={path: Picture(path, 1600, 1000, ())},
                )
                self.assertLess(rendered.index("Last."), rendered.index("<figure"))
                self.assertLess(rendered.index("</figure>"), rendered.index("Afterwards."))

    def test_workflow_guide_distinguishes_app_cli_and_shared_sections(self):
        guide = Guide("Reference", "workflow-reference", "docs/workflow-reference.md", "Workflows", "Configure workflows.")
        rendered, headings, sections = render_guide(
            """# Workflows

## Editing and publishing in Stedra

Use the Workflows editor.

### Draft validation

Check the graph.

## Running and reporting

Run `sted status`.

## HTTP API

The server provides its own reference.
""",
            guide, {}, {}, "main",
        )
        self.assertIn('data-doc-audience="app"', rendered)
        self.assertIn('data-doc-audience="cli"', rendered)
        self.assertEqual(rendered.count("docs-scoped-section"), 3)
        self.assertEqual([heading.audience for heading in headings], ["app", "app", "cli", "shared"])
        self.assertEqual([section["audience"] for section in sections], ["app", "app", "cli", "shared"])

    def test_workflow_outline_does_not_duplicate_the_upstream_link_list(self):
        guide = Guide("Reference", "workflow-reference", "docs/workflow-reference.md", "Workflows", "Configure workflows.")
        rendered, headings, _ = render_guide(
            "# Workflows\n\n- [Where workflows live](#where-workflows-live)\n"
            "- [Steps](#steps)\n\n## Where workflows live\n\n## Steps\n\n- Write a spec.\n",
            guide, {}, {}, "main",
        )
        self.assertNotIn('href="#where-workflows-live"', rendered)
        self.assertIn("<li>Write a spec.</li>", rendered)
        self.assertEqual([heading.id for heading in headings], ["where-workflows-live", "steps"])

    def test_app_guide_mermaid_diagrams_render_with_heading_specific_alt_text(self):
        guide = Guide("Getting started", "app", "docs/app.md", "Desktop and web app", "Use the app.", audience="app")
        connection_diagram = "flowchart LR\n  Web --> Server\n"
        lifecycle_diagram = "flowchart LR\n  Work --> Review\n"
        markdown = (
            "# Desktop and web app\n\n"
            "## How the app connects\n\n```mermaid\n"
            f"{connection_diagram}```\n\n"
            "## From work item to review\n\n```mermaid\n"
            f"{lifecycle_diagram}```\n"
        )

        def render_svg(command, **_kwargs):
            output_path = Path(command[command.index("--output") + 1])
            output_path.write_text("<svg xmlns=\"http://www.w3.org/2000/svg\"></svg>", encoding="utf-8")
            return subprocess.CompletedProcess(command, 0, stdout="", stderr="")

        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary)
            with patch("scripts.build_docs.subprocess.run", side_effect=render_svg):
                diagrams = render_mermaid_diagrams(markdown, guide, output)

            expected_alt = {
                connection_diagram: (
                    "Web and desktop apps connect to the Stedra server, which works with project "
                    "repositories, workflows, and coding-agent execution."
                ),
                lifecycle_diagram: (
                    "Open a project, create or import work, and run a workflow. At a gate you decide and the run "
                    "continues; at the end you inspect the result."
                ),
            }
            self.assertEqual(set(diagrams), set(expected_alt))
            for source, alt in expected_alt.items():
                with self.subTest(source=source):
                    image, actual_alt, caption = diagrams[source].src, diagrams[source].alt, diagrams[source].caption
                    self.assertTrue(image.startswith("../assets/diagrams/app-"))
                    self.assertTrue(image.endswith(".svg"))
                    self.assertEqual(actual_alt, alt)
                    self.assertEqual(caption, "How the app connects" if source == connection_diagram else "From work item to review")
                    generated = output / "docs" / "assets" / "diagrams" / Path(image).name
                    self.assertTrue(generated.is_file())
                    self.assertTrue(generated.read_text(encoding="utf-8").startswith("<svg"))

    def test_app_guide_mermaid_render_errors_name_the_heading(self):
        guide = Guide("Getting started", "app", "docs/app.md", "Desktop and web app", "Use the app.", audience="app")
        markdown = (
            "# Desktop and web app\n\n"
            "## From work item to review\n\n"
            "```mermaid\nflowchart LR\n  Work --> Review\n```\n"
        )
        failed = subprocess.CompletedProcess(["npm"], 1, stdout="", stderr="invalid Mermaid syntax")

        with tempfile.TemporaryDirectory() as temporary:
            with patch("scripts.build_docs.subprocess.run", return_value=failed):
                with self.assertRaisesRegex(
                    ValueError,
                    "docs/app.md: Mermaid diagram under 'From work item to review' failed to render: invalid Mermaid syntax",
                ):
                    render_mermaid_diagrams(markdown, guide, Path(temporary))

    def test_app_guide_screenshots_follow_their_sections(self):
        guide = Guide("Getting started", "app", "docs/app.md", "Desktop and web app", "Use the app.", audience="app")
        # Every placement the build makes, so a new one is covered as soon as it is added.
        placements = tuple(
            (section_id.replace("-", " ").capitalize(), section_id, name)
            for section_id, name in GUIDE_SCREENSHOTS["app"].items()
        )
        markdown = "# Desktop and web app\n\n" + "".join(
            f"## {heading}\n\nRead {heading}.\n\n" for heading, _section_id, _image in placements
        )
        assets = {}
        pictures = {}
        for _heading, _section_id, name in placements:
            path = f"{SCREENSHOT_DIR}/{name}.png"
            assets[path] = path
            variant = f"{SCREENSHOT_DIR}/{name}-640.webp"
            pictures[path] = Picture(path, 1600, 900, ((variant, 640),))

        rendered, _, _ = render_guide(markdown, guide, {}, assets, "origin/main", pictures=pictures)

        for index, (heading, section_id, name) in enumerate(placements):
            with self.subTest(section_id=section_id):
                section_text = rendered.index(f"<p>Read {heading}.</p>")
                figure_start = rendered.index(f'<figure class="docs-figure">', section_text)
                figure_end = rendered.index("</figure>", figure_start) + len("</figure>")
                figure = rendered[figure_start:figure_end]
                self.assertIn(f'<h2 id="{section_id}">{heading}</h2>', rendered)
                self.assertIn(f'<img src="../assets/stedra/{name}.png"', figure)
                self.assertIn(f'srcset="../assets/stedra/{name}-640.webp 640w"', figure)
                self.assertRegex(figure, r'alt="[^"]+"')
                self.assertRegex(figure, r'<figcaption><strong>[^<]+</strong>')
                self.assertIn("data-image-viewer", figure)
                self.assertLess(section_text, figure_start)
                if index + 1 < len(placements):
                    next_heading = placements[index + 1][0]
                    next_section_id = placements[index + 1][1]
                    next_heading_position = rendered.index(f'<h2 id="{next_section_id}">{next_heading}</h2>')
                    self.assertLess(figure_start, next_heading_position)

    def test_app_guide_missing_screenshot_asset_fails_explicitly(self):
        guide = Guide("Getting started", "app", "docs/app.md", "Desktop and web app", "Use the app.", audience="app")

        with self.assertRaisesRegex(
            ValueError,
            "docs/app.md: screenshot not found: docs/assets/stedra/projects.png",
        ):
            render_guide(
                "# Desktop and web app\n\n## Projects and dashboard\n\nRead the project overview.",
                guide,
                {},
                {},
                "origin/main",
                pictures={},
            )
