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

    def test_build_publishes_every_script_the_pages_load(self):
        build = (ROOT / "scripts/build_pages.py").read_text(encoding="utf-8")
        pages = (ROOT / "index.html").read_text(encoding="utf-8") + (
            ROOT / "scripts/docs_page.html"
        ).read_text(encoding="utf-8")

        scripts = set(re.findall(r'<script src="(?:\.|\$root)/([\w-]+\.js)"', pages))
        self.assertEqual(scripts, {"site.js", "run-demo.js", "motion.js", "external-links.js"})
        for script in scripts:
            self.assertIn(f'"{script}"', build)

    def test_quickstart_copy_buttons_show_accessible_icons(self):
        homepage = (ROOT / "index.html").read_text(encoding="utf-8")

        self.assertEqual(homepage.count('class="copy-button"'), 2)
        self.assertEqual(homepage.count('<svg aria-hidden="true" viewBox="0 0 24 24">'), 2)
        self.assertIn('aria-label="Copy install commands"', homepage)
        self.assertIn('aria-label="Copy build commands"', homepage)


if __name__ == "__main__":
    unittest.main()
