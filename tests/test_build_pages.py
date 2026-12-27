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
