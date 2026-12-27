import argparse
from html import escape
from pathlib import Path
from shutil import copy2, copytree
from urllib.parse import urlsplit
from xml.etree import ElementTree

from build_docs import GUIDES, build_docs


ROOT = Path(__file__).resolve().parents[1]
URL_METADATA = "<!-- Pages URL metadata -->"


def build(base_url: str, output: Path, docs_source: Path, docs_ref: str) -> None:
    parts = urlsplit(base_url)
    if (
        parts.scheme != "https"
        or not parts.hostname
        or parts.username is not None
        or parts.query
        or parts.fragment
    ):
        raise ValueError("Pages base URL must be an absolute HTTPS site URL.")

    canonical = base_url.rstrip("/") + "/"
    image = canonical + "assets/stedra_github_social_preview.png"
    image_alt = "Stedra social preview: reliable AI coding, human on the loop."
    metadata = (
        f'<link rel="canonical" href="{escape(canonical)}">\n'
        f'  <meta property="og:url" content="{escape(canonical)}">\n'
        f'  <meta property="og:image" content="{escape(image)}">\n'
        '  <meta property="og:image:width" content="1280">\n'
        '  <meta property="og:image:height" content="640">\n'
        f'  <meta property="og:image:alt" content="{escape(image_alt)}">\n'
        f'  <meta name="twitter:image" content="{escape(image)}">\n'
        f'  <meta name="twitter:image:alt" content="{escape(image_alt)}">'
    )
    index = (ROOT / "index.html").read_text(encoding="utf-8")
    if index.count(URL_METADATA) != 1:
        raise ValueError("Expected one Pages URL metadata marker in index.html.")

    output.mkdir(parents=True)
    index = index.replace(URL_METADATA, metadata).replace('href="./_site/docs/', 'href="./docs/')
    (output / "index.html").write_text(index, encoding="utf-8")
    (output / ".nojekyll").touch()
    for name in (
        "styles.css",
        "site.js",
        "run-demo.js",
        "motion.js",
        "promo-video.js",
        "external-links.js",
    ):
        copy2(ROOT / name, output / name)
    copytree(ROOT / "assets", output / "assets")
    copy2(
        ROOT / "marketing/videos/produced/stedra_hero_promo_1080p-animated_female.mp4",
        output / "assets/stedra_hero_promo_1080p-animated_female.mp4",
    )
    copy2(
        ROOT / "marketing/videos/produced/stedra_hero_promo_poster.jpg",
        output / "assets/stedra_hero_promo_poster.jpg",
    )

    routes = build_docs(docs_source, docs_ref, output, canonical)
    llms = (ROOT / "llms.txt").read_text(encoding="utf-8").rstrip()
    docs_list = "\n".join(
        f"- [{guide.title}]({canonical}{guide.route}): {guide.description}" for guide in GUIDES
    )
    (output / "llms.txt").write_text(
        f"{llms}\n\n## Documentation\n\n{docs_list}\n"
        f"- [OpenAPI definition]({canonical}docs/openapi.json): Machine-readable Stedra HTTP API schema.\n",
        encoding="utf-8",
    )

    sitemap = ElementTree.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for route in ["", *routes]:
        page = ElementTree.SubElement(sitemap, "url")
        ElementTree.SubElement(page, "loc").text = canonical + route
    ElementTree.ElementTree(sitemap).write(output / "sitemap.xml", encoding="utf-8", xml_declaration=True)

    # Crawlers only look for robots.txt at the host root, not under a project path.
    if not parts.path.strip("/"):
        (output / "robots.txt").write_text(
            f"User-agent: *\nAllow: /\nSitemap: {canonical}sitemap.xml\n", encoding="utf-8"
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build the Stedra GitHub Pages artifact.")
    parser.add_argument("--base-url", required=True, help="Public URL, including any project path.")
    parser.add_argument("--output", required=True, type=Path, help="A new directory for the artifact.")
    parser.add_argument("--docs-source", required=True, type=Path, help="Checkout of the public Stedra repository.")
    parser.add_argument("--docs-ref", default="main", help="Upstream Git ref for source links.")
    args = parser.parse_args()
    try:
        build(args.base_url, args.output, args.docs_source, args.docs_ref)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Pages build failed: {error}\n")
