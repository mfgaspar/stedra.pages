import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class PagesTests(unittest.TestCase):
    def test_supported_coding_agents_show_local_brand_marks(self):
        homepage = (ROOT / "index.html").read_text(encoding="utf-8")
        logo_files = (
            "anthropic.svg",
            "github-copilot.svg",
            "cursor.svg",
            "openai-codex.svg",
            "google-antigravity.svg",
        )

        for logo in logo_files:
            with self.subTest(logo=logo):
                self.assertIn(f'src="./assets/agents/{logo}"', homepage)
                self.assertTrue((ROOT / "assets/agents" / logo).is_file())

    def test_hero_links_to_benefits_before_github(self):
        homepage = (ROOT / "index.html").read_text(encoding="utf-8")
        hero_actions = homepage.split('<div class="actions">', 1)[1].split("</div>", 1)[0]

        self.assertIn('href="#benefits">What you get with Stedra', hero_actions)
        self.assertLess(hero_actions.index("Get started"), hero_actions.index("What you get with Stedra"))
        self.assertLess(hero_actions.index("What you get with Stedra"), hero_actions.index("View on GitHub"))
        self.assertIn('id="benefits"', homepage)

    def test_homepage_screenshot_uses_the_shared_image_viewer(self):
        homepage = (ROOT / "index.html").read_text(encoding="utf-8")

        self.assertRegex(
            homepage,
            r'<a href="\./assets/project-queue\.png"[^>]*data-image-viewer[^>]*>',
        )
        self.assertIn('<script src="./docs/image-viewer.js" defer></script>', homepage)
        self.assertIn('<dialog class="image-viewer" id="image-viewer"', homepage)
        self.assertIn(
            '<button class="image-viewer-close" type="button" aria-label="Close full-size image">×</button>',
            homepage,
        )

    def test_homepage_video_follows_engines_section(self):
        homepage = (ROOT / "index.html").read_text(encoding="utf-8")

        demo_position = homepage.index('<figure class="run"')
        engines_position = homepage.index('<div class="engines">')
        engines_end = homepage.index(
            '    </div>\n\n    <section class="section promo-section" aria-labelledby="promo-title">',
            engines_position,
        )
        promo_section_position = homepage.index(
            '<section class="section promo-section" aria-labelledby="promo-title">'
        )
        heading = '<h2 id="promo-title">See Stedra in action.</h2>'
        description = (
            "<p>Watch how Stedra keeps people in control while coding agents turn "
            "clear intent into changes checked against your spec.</p>"
        )
        heading_position = homepage.index(heading)
        description_position = homepage.index(description)
        self.assertIn('class="promo-video wrap"', homepage)
        video_position = homepage.index('<figure class="promo-video wrap">')
        workflow_position = homepage.index('<section class="section wrap" id="workflow"')

        self.assertLess(demo_position, engines_position)
        self.assertLess(engines_end, video_position)
        self.assertLess(promo_section_position, heading_position)
        self.assertLess(heading_position, description_position)
        self.assertLess(description_position, video_position)
        self.assertLess(video_position, workflow_position)
        self.assertEqual(homepage.count(heading), 1)
        self.assertEqual(homepage.count(description), 1)
        self.assertIn("data-run-demo", homepage[demo_position:])

    def test_homepage_video_keeps_native_controls_and_starts_muted(self):
        homepage = (ROOT / "index.html").read_text(encoding="utf-8")
        video = re.search(r"<video\b([^>]*)>", homepage)

        self.assertIsNotNone(video)
        attributes = video.group(1)
        self.assertIn("controls", attributes)
        self.assertIn("muted", attributes)
        self.assertIn('preload="none"', attributes)
        self.assertNotRegex(attributes, r"\bautoplay\b")

    def test_homepage_video_uses_animated_female_asset(self):
        homepage = (ROOT / "index.html").read_text(encoding="utf-8")
        asset_url = "./assets/stedra_hero_promo_1080p-animated_female.mp4"

        self.assertEqual(homepage.count(asset_url), 2)
        self.assertNotIn("./assets/stedra_hero_promo_1080p.mp4", homepage)

    def test_homepage_video_removes_generic_caption(self):
        homepage = (ROOT / "index.html").read_text(encoding="utf-8")

        self.assertNotIn("<figcaption>Stedra hero promo video.</figcaption>", homepage)

    def test_homepage_video_has_accessible_name(self):
        homepage = (ROOT / "index.html").read_text(encoding="utf-8")
        video = re.search(r"<video\b([^>]*)>", homepage)

        self.assertIsNotNone(video)
        self.assertIn('aria-label="Stedra promo video"', video.group(1))
        self.assertIn("controls", video.group(1))

    def test_homepage_video_has_poster(self):
        homepage = (ROOT / "index.html").read_text(encoding="utf-8")
        video = re.search(r"<video\b([^>]*)>", homepage)

        self.assertIsNotNone(video)
        self.assertIn('poster="./assets/stedra_hero_promo_poster.jpg"', video.group(1))

    def test_homepage_video_declares_intrinsic_dimensions(self):
        homepage = (ROOT / "index.html").read_text(encoding="utf-8")
        video = re.search(r"<video\b([^>]*)>", homepage)
        stylesheet = (ROOT / "styles.css").read_text(encoding="utf-8")

        self.assertIsNotNone(video)
        self.assertIn('width="1920"', video.group(1))
        self.assertIn('height="1080"', video.group(1))
        self.assertIn(".promo-video video {", stylesheet)
        video_rule = stylesheet.split(".promo-video video {", 1)[1].split("}", 1)[0]
        self.assertIn("width: 100%;", video_rule)
        self.assertIn("height: auto;", video_rule)

    def test_build_publishes_every_script_the_pages_load(self):
        build = (ROOT / "scripts/build_pages.py").read_text(encoding="utf-8")
        pages = (ROOT / "index.html").read_text(encoding="utf-8") + (
            ROOT / "scripts/docs_page.html"
        ).read_text(encoding="utf-8")

        scripts = set(re.findall(r'<script src="(?:\.|\$root)/([\w-]+\.js)"', pages))
        self.assertEqual(
            scripts,
            {"site.js", "run-demo.js", "motion.js", "promo-video.js", "external-links.js"},
        )
        for script in scripts:
            self.assertIn(f'"{script}"', build)

    def test_quickstart_copy_buttons_show_accessible_icons(self):
        homepage = (ROOT / "index.html").read_text(encoding="utf-8")

        self.assertEqual(homepage.count('class="copy-button"'), 1)
        self.assertEqual(homepage.count('<svg aria-hidden="true" viewBox="0 0 24 24">'), 1)
        self.assertIn('aria-label="Copy server command"', homepage)

    def test_quickstart_installs_server_and_opens_web_app(self):
        homepage = (ROOT / "index.html").read_text(encoding="utf-8")
        quickstart_start = homepage.index('id="quickstart"')
        quickstart_end = homepage.index("</section>", quickstart_start)
        quickstart = homepage[quickstart_start:quickstart_end]
        install_guide = (ROOT / "docs/install.md").read_text(encoding="utf-8")

        self.assertIn('href="https://github.com/mfgaspar/stedra/releases"', quickstart)
        self.assertIn("Download latest release", quickstart)
        self.assertIn("Server package", quickstart)
        self.assertIn("./_site/docs/coding-agents/index.html", quickstart)
        self.assertIn("./sted serve", quickstart)
        self.assertIn("http://127.0.0.1:8765", quickstart)
        self.assertNotIn("git clone", quickstart)
        self.assertIn("./sted serve", install_guide)
        self.assertIn(r".\sted.exe serve", install_guide)
        self.assertIn("http://127.0.0.1:8765", install_guide)
        self.assertIn("Keep the `_internal` folder beside the executable", install_guide)
        self.assertIn("Advanced: install from a source checkout", install_guide)


if __name__ == "__main__":
    unittest.main()
