import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = str(ROOT / "scripts")
sys.path.insert(0, SCRIPTS)
try:
    import build_pages
finally:
    sys.path.remove(SCRIPTS)


class BuildPagesTests(unittest.TestCase):
    @patch("build_pages.build_docs", return_value=[])
    def test_build_uses_social_preview_for_homepage_and_keeps_seo_files(self, _build_docs):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "site"
            with patch("build_pages.copy2"):
                build_pages.build("https://example.test/stedra/", output, Path(temporary), "main")

            homepage = (output / "index.html").read_text(encoding="utf-8").split("</head>", 1)[0]
            social_image = "https://example.test/stedra/assets/stedra_github_social_preview.png"
            self.assertIn(f'<meta property="og:image" content="{social_image}">', homepage)
            self.assertIn(f'<meta name="twitter:image" content="{social_image}">', homepage)
            self.assertIn('<meta property="og:image:width" content="1280">', homepage)
            self.assertIn('<meta property="og:image:height" content="640">', homepage)
            self.assertIn('<meta property="og:image:alt" content="Stedra social preview: reliable AI coding, human on the loop.">', homepage)
            self.assertIn('<meta name="twitter:image:alt" content="Stedra social preview: reliable AI coding, human on the loop.">', homepage)
            self.assertIn('<link rel="canonical" href="https://example.test/stedra/">', homepage)
            self.assertIn("<loc>https://example.test/stedra/</loc>", (output / "sitemap.xml").read_text())
            self.assertFalse((output / "robots.txt").exists())
            self.assertEqual(
                (output / "assets/stedra_github_social_preview.png").read_bytes(),
                (ROOT / "assets/stedra_github_social_preview.png").read_bytes(),
            )

    @patch("build_pages.build_docs", return_value=[])
    def test_build_copies_animated_female_promo_video_to_assets(self, _build_docs):
        source = ROOT / "marketing/videos/produced/stedra_hero_promo_1080p-animated_female.mp4"

        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "site"
            build_pages.build("https://example.test/", output, Path(temporary), "main")

            generated = output / "assets/stedra_hero_promo_1080p-animated_female.mp4"
            self.assertTrue(generated.is_file())
            self.assertEqual(generated.read_bytes(), source.read_bytes())

    @patch("build_pages.build_docs", return_value=[])
    def test_build_copies_promo_poster_to_assets(self, _build_docs):
        source = ROOT / "marketing/videos/produced/stedra_hero_promo_poster.jpg"

        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "site"
            build_pages.build("https://example.test/", output, Path(temporary), "main")

            generated = output / "assets/stedra_hero_promo_poster.jpg"
            self.assertTrue(generated.is_file())
            self.assertEqual(generated.read_bytes(), source.read_bytes())


if __name__ == "__main__":
    unittest.main()
