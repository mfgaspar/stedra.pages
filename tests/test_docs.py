import unittest

from scripts.build_docs import SCREENSHOT_DIR, Guide, Picture, guide_groups, render_guide


class DocumentationTests(unittest.TestCase):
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

    def test_walkthrough_keeps_secondary_screenshots_available_as_links(self):
        guide = Guide("Guides", "software-factory", "docs/stedra.md", "How Stedra works", "Walkthrough.")
        connect = f"{SCREENSHOT_DIR}/connect.png"
        run = f"{SCREENSHOT_DIR}/run-details.png"
        rendered, _, _ = render_guide(
            "# Walkthrough\n\n![Add a server](assets/stedra/connect.png)\n\n"
            "![Follow a run](assets/stedra/run-details.png)\n",
            guide, {}, {connect: connect, run: run}, "main",
            pictures={connect: Picture(connect, 1600, 900, ()), run: Picture(run, 1600, 900, ())},
        )
        self.assertIn('<a href="../assets/stedra/connect.png">View screenshot: Add a server</a>', rendered)
        self.assertIn('<img src="../assets/stedra/run-details.png" alt="Follow a run"', rendered)
        self.assertEqual(rendered.count('<figure class="docs-figure">'), 1)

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
