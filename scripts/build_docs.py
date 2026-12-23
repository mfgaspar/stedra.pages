import hashlib
import json
import posixpath
import re
import subprocess
import tempfile
import unicodedata
from dataclasses import dataclass
from html import escape
from pathlib import Path
from shutil import copy2
from string import Template
from typing import Literal
from urllib.parse import quote, unquote, urlsplit, urlunsplit

from markdown_it import MarkdownIt
from markdown_it.token import Token
from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/mfgaspar/stedra"
SCREENSHOT_DIR = "docs/assets/stedra"
Audience = Literal["shared", "app", "cli"]
AUDIENCE_LABELS = {"shared": "Shared", "app": "App (UI)", "cli": "CLI"}
OPERATING_SYSTEMS = {"windows", "macos", "linux"}
MERMAID_RENDER_GUIDES = {"app", "software-factory"}
MERMAID_ALT_TEXT = {
    ("app", "How the app connects"): (
        "Web and Electron clients connect to the Stedra server, which works with project "
        "repositories, workflows, and coding-agent execution."
    ),
    ("app", "From work item to review"): (
        "Users connect a server, create or import work, follow a run, answer configured "
        "gates, and inspect changes and traceability."
    ),
    ("software-factory", "2. Architecture"): (
        "Stedra system map showing the web and desktop apps, CLI, server, workflow engine, "
        "coding agent, feature worktree, registered repositories, and store."
    ),
    ("software-factory", "Deployment architecture"): (
        "Local demo deployment showing browser and desktop clients connecting to the API, "
        "which runs the workflow engine and uses the Stedra store and registered repositories."
    ),
}


@dataclass(frozen=True)
class Guide:
    group: str
    slug: str
    source: str
    title: str
    description: str
    site_owned: bool = False
    audience: Audience = "shared"

    @property
    def route(self) -> str:
        return f"docs/{self.slug}/"


@dataclass(frozen=True)
class Heading:
    id: str
    text: str
    level: int
    audience: Audience


@dataclass(frozen=True)
class Picture:
    path: str
    width: int
    height: int
    variants: tuple[tuple[str, int], ...]


@dataclass(frozen=True)
class Screenshot:
    label: str
    alt: str
    caption: str


SCREENSHOTS = {
    "connect": Screenshot("Connect", "Server list beside the Add server form.",
                          "Enter the Stedra server URL in Add Server, then select the server before opening a project."),
    "projects": Screenshot("Projects", "Projects overview with activity summaries and project cards.",
                           "Use the overview to scan server activity, then open a project to see its work queue."),
    "new-work-item": Screenshot("New work item", "New Feature or Bug form with workflow and execution parameters.",
                                "Describe the intended outcome, then review the proposal before adding the work item."),
    "upstream-import": Screenshot("Backlog import", "Import view with a provider selector, sample badge, and issue list.",
                                   "Check the selected provider and the sample-data label before selecting issues to import."),
    "intention-foundation": Screenshot("Intention Foundation", "Foundation conversation next to the Workspace document panel.",
                                        "Discuss project intent in the conversation, and use Workspace to inspect the guidance as it changes."),
    "review-gate": Screenshot("Review gate", "A paused work item showing review evidence and decision controls.",
                               "Read the gate evidence and decision effects before choosing whether the run should continue."),
    "run-details": Screenshot("Run details", "Pipeline steps alongside execution details, verification evidence, and file changes.",
                               "Select a pipeline step to inspect what it did; compare that step's evidence with the overall run result."),
    "workflows": Screenshot("Workflow editor", "Read-only graph preview beside editable YAML and the step inspector.",
                             "Edit the YAML in Split view; use the graph and step inspector to check how the server interprets it."),
}

WALKTHROUGH_SCREENSHOTS = {"upstream-import", "run-details"}

GUIDE_SCREENSHOTS = {
    "app": {
        "servers-and-sign-in": "connect",
        "projects-and-dashboard": "projects",
        "new-work-item": "new-work-item",
        "backlog-import": "upstream-import",
        "intention-and-foundation": "intention-foundation",
        "run-details": "run-details",
        "gate-review": "review-gate",
        "workflows": "workflows",
    },
    "intention": {"document-guidance": "intention-foundation"},
    "workflow-reference": {"editing-and-publishing-in-stedra": "workflows"},
}

SECTION_AUDIENCES: dict[str, dict[str, Audience]] = {
    "coding-agents": {
        "choose-an-agent-in-the-app": "app",
        "set-the-default-for-cli-builds": "cli",
    },
    "install": {
        "stedra-app": "app",
        "1-intention-foundation": "app",
        "3-delivery-compose-build": "cli",
        "workflows": "cli",
        "by-hand": "cli",
    },
    "workflow-reference": {
        "editing-and-publishing-in-stedra": "app",
        "running-and-reporting": "cli",
    },
    "software-factory": {
        "launch-the-web-app": "app",
        "4-full-functionality-walkthrough": "app",
    },
    "troubleshooting": {
        "sted-or-the-coding-agent-is-not-found": "cli",
        "the-app-cannot-connect-or-a-project-is-missing": "app",
        "a-work-item-will-not-start": "app",
        "imported-backlog-issues-do-not-appear": "app",
    },
}


GUIDES = (
    Guide("Getting started", "install", "README.md", "Install Stedra and run your first build",
          "Install the sted CLI on macOS, Linux, or Windows and run a workflow in your Git repository."),
    Guide("Getting started", "coding-agents", "docs/coding-agents.md", "Configure your coding agent",
          "Set up Claude Code, GitHub Copilot, Cursor, OpenAI Codex, or Google Antigravity for the app or CLI.",
          site_owned=True),
    Guide("Getting started", "app", "docs/app.md", "Desktop and web app",
          "Connect to a Stedra server, manage projects and work items, and review runs.",
          audience="app"),
    Guide("Getting started", "demo", "app/dev/README.md", "Try the demo",
          "Run the demo server, explore seeded projects, or try a real workflow in the Todo Lite sample repository."),
    Guide("Guides", "intention", "docs/intention.md", "Intention Foundation",
          "Develop reusable project guidance with a coding agent, choose documents, and carry committed guidance into delivery runs.",
          audience="app"),
    Guide("Guides", "software-factory", "docs/stedra.md", "How Stedra works",
          "Explore the architecture and follow a complete delivery walkthrough."),
    Guide("Guides", "custom-workflows", "docs/custom-workflows.md", "Writing workflows and hooks",
          "Create, validate, and publish a workflow with YAML examples.",
          audience="cli"),
    Guide("Reference", "cli", "docs/cli.md", "CLI reference",
          "Look up sted commands, configuration, review decisions, scheduling, and telemetry.",
          audience="cli"),
    Guide("Reference", "api", "docs/api.md", "HTTP API reference",
          "Explore authentication, endpoints, live events, and the downloadable OpenAPI definition."),
    Guide("Reference", "workflow-reference", "docs/workflow-reference.md", "Workflow reference",
          "Look up built-in workflows, coding engines, YAML schemas, steps, inputs, hooks, and workflow expressions."),
    Guide("Operations", "deploy", "docs/deploy.md", "Deploy the Stedra server",
          "Set up the server with Docker Compose, Kubernetes, or Helm and configure authentication, persistence, and secrets."),
    Guide("Operations", "secure-environment", "docs/secure-environment.md", "Secure environment architecture",
          "Review the proposed deployment architecture, threat model, and boundaries between the server and coding agents."),
    Guide("Operations", "troubleshooting", "docs/troubleshooting.md", "Troubleshooting",
          "Diagnose installation, connection, permissions, backlog import, and workflow run problems.", site_owned=True),
)


def relative_url(from_route: str, to_route: str) -> str:
    target = f"{to_route}index.html" if to_route.endswith("/") else to_route
    return posixpath.relpath(target, from_route)


def source_url(path: str, ref: str) -> str:
    return f"{REPO}/blob/{quote(ref, safe='')}/{quote(path)}"


def audience_badge(audience: Audience) -> str:
    return f'<span class="docs-audience">{AUDIENCE_LABELS[audience]}</span>'


def prepare_picture(path: str, output: Path) -> Picture:
    variants = []
    with Image.open(output / path) as image:
        width, height = image.size
        image = image.convert("RGB")
        for size in sorted({min(width, limit) for limit in (640, 960, 1600)}):
            ratio = max(1, round(height * size / width))
            variant = f"{path.removesuffix('.png')}-{size}.webp"
            image.resize((size, ratio), Image.Resampling.LANCZOS).save(
                output / variant, "WEBP", quality=86, method=6
            )
            variants.append((variant, size))
    return Picture(path, width, height, tuple(variants))


def screenshot_figure(route: str, picture: Picture, details: Screenshot, alt: str = "") -> str:
    full_size = escape(relative_url(route, picture.path))
    srcset = ", ".join(f"{escape(relative_url(route, path))} {width}w" for path, width in picture.variants)
    return (
        '<figure class="docs-figure">\n'
        '<picture>\n'
        f'<source type="image/webp" srcset="{srcset}" '
        'sizes="auto, (max-width: 730px) 90vw, (max-width: 1280px) 67vw, 930px">\n'
        f'<img src="{full_size}" alt="{escape(alt or details.alt)}" '
        f'width="{picture.width}" height="{picture.height}" loading="lazy" decoding="async">\n'
        '</picture>\n'
        f'<figcaption><strong>{escape(details.label)}</strong> '
        f'<span class="docs-figure-label">Demo screenshot</span><br>{escape(details.caption)} '
        f'<a href="{full_size}" data-image-viewer aria-label="Open full size: {escape(details.label)}">Open full size</a></figcaption>\n'
        '</figure>\n'
    )


def inline_text(tokens: list[Token]) -> str:
    return "".join(
        inline_text(token.children) if token.children else
        token.content if token.type in {"text", "code_inline", "image"} else
        " " if token.type in {"softbreak", "hardbreak"} else ""
        for token in tokens
    )


def render_mermaid_diagrams(markdown: str, guide: Guide, output: Path) -> dict[str, tuple[str, str, str]]:
    if guide.slug not in MERMAID_RENDER_GUIDES:
        return {}

    tokens = MarkdownIt("commonmark", {"html": True}).enable(["table", "strikethrough"]).parse(markdown)
    diagrams = {}
    heading = guide.title
    for index, token in enumerate(tokens):
        if token.type == "heading_open":
            heading = inline_text(tokens[index + 1].children or []).strip()
        elif token.type == "fence" and token.info.strip() == "mermaid":
            digest = hashlib.sha256(token.content.encode("utf-8")).hexdigest()[:16]
            asset_path = f"docs/assets/diagrams/{guide.slug}-{digest}.svg"
            destination = output / asset_path
            destination.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory(prefix="stedra-mermaid-") as temporary:
                source_path = Path(temporary) / "diagram.mmd"
                source_path.write_text(token.content, encoding="utf-8")
                try:
                    result = subprocess.run(
                        [
                            "npm", "exec", "--", "mmdc", "--quiet",
                            "--input", str(source_path), "--output", str(destination),
                            "--theme", "neutral", "--backgroundColor", "transparent",
                        ],
                        cwd=ROOT, capture_output=True, text=True, check=False,
                    )
                except FileNotFoundError as error:
                    raise ValueError(
                        "Mermaid rendering requires Node.js and the project dependencies; run `npm ci`."
                    ) from error
            if result.returncode:
                detail = (result.stderr or result.stdout).strip()
                raise ValueError(f"{guide.source}: Mermaid diagram under {heading!r} failed to render: {detail}")
            if not destination.is_file() or not destination.read_text(encoding="utf-8").lstrip().startswith("<svg"):
                raise ValueError(f"{guide.source}: Mermaid renderer did not produce an SVG for {heading!r}.")
            diagrams[token.content] = (
                relative_url(guide.route, asset_path),
                MERMAID_ALT_TEXT.get((guide.slug, heading), f"{heading} diagram"),
                heading,
            )
    return diagrams


def remove_workflow_outline(tokens: list[Token]) -> list[Token]:
    for start, token in enumerate(tokens):
        if token.type == "heading_open" and token.tag != "h1":
            break
        if token.type != "bullet_list_open" or token.level != 0:
            continue
        for end in range(start + 1, len(tokens)):
            if tokens[end].type == "bullet_list_close" and tokens[end].level == token.level:
                paragraphs = [item.children or [] for item in tokens[start:end] if item.type == "inline"]
                destinations = [
                    [child.attrGet("href") for child in parts if child.type == "link_open"] for parts in paragraphs
                ]
                if (
                    destinations and destinations[0] == ["#where-workflows-live"]
                    and all(links and all(str(link).startswith("#") for link in links) for links in destinations)
                ):
                    return tokens[:start] + tokens[end + 1:]
                return tokens
    return tokens


def prepare_os_markers(tokens: list[Token], source: str) -> list[Token]:
    active = False

    def inspect(token: Token) -> None:
        nonlocal active
        if token.type == "html_block":
            content = token.content.strip()
            if re.search(r"<!--\s*/?docs-os\b", content):
                opening = re.fullmatch(r"<!--\s*docs-os:([^<>]+?)\s*-->", content)
                closing = re.fullmatch(r"<!--\s*/docs-os\s*-->", content)
                if opening:
                    if active:
                        raise ValueError(f"{source}: nested docs-os markers are not allowed")
                    systems = [value.strip() for value in opening.group(1).split(",")]
                    if (
                        not systems
                        or any(system not in OPERATING_SYSTEMS for system in systems)
                        or len(set(systems)) != len(systems)
                    ):
                        raise ValueError(f"{source}: invalid docs-os identifier: {content}")
                    token.type = "docs_os_open"
                    token.meta["operating_systems"] = systems
                    active = True
                elif closing:
                    if not active:
                        raise ValueError(f"{source}: unmatched docs-os closing marker")
                    token.type = "docs_os_close"
                    active = False
                else:
                    raise ValueError(f"{source}: malformed docs-os marker: {content}")
        elif token.type == "html_inline" and re.search(r"<!--\s*/?docs-os\b", token.content):
            raise ValueError(f"{source}: docs-os markers must occupy their own Markdown block")
        for child in token.children or []:
            inspect(child)

    for token in tokens:
        inspect(token)
    if active:
        raise ValueError(f"{source}: unclosed docs-os marker")
    return tokens


def render_guide(
    markdown: str, guide: Guide, routes: dict[str, str], assets: dict[str, str], ref: str,
    *, pictures: dict[str, Picture] | None = None,
    diagrams: dict[str, tuple[str, str, str]] | None = None,
) -> tuple[str, list[Heading], list[dict[str, object]]]:
    md = MarkdownIt("commonmark", {"html": True}).enable(["table", "strikethrough"])
    md.renderer.rules["html_block"] = md.renderer.rules["html_inline"] = lambda *_: ""
    md.renderer.rules["table_open"] = lambda *_: '<div class="docs-table" tabindex="0"><table>\n'
    md.renderer.rules["table_close"] = lambda *_: "</table></div>\n"
    tokens = prepare_os_markers(md.parse(markdown), guide.source)
    if guide.slug == "workflow-reference":
        tokens = remove_workflow_outline(tokens)
    ids: set[str] = set()
    headings: list[Heading] = []
    sections: list[dict[str, object]] = []
    page_url = relative_url("docs/", guide.route)
    intro = {"title": guide.title, "heading": "", "url": page_url, "audience": guide.audience}
    section = intro
    shared_text: list[str] = []
    os_text: dict[str, list[str]] = {}
    active_os: tuple[str, ...] | None = None
    removed_title: int | None = None
    extra: dict[int, list[Token]] = {}
    placements = GUIDE_SCREENSHOTS.get(guide.slug, {}).copy() if pictures is not None else {}
    audience_overrides = SECTION_AUDIENCES.get(guide.slug, {})
    audience_stack: list[tuple[int, Audience]] = []
    scoped_section = False

    def add_search_text(value: str) -> None:
        if active_os is None:
            shared_text.append(value)
            return
        for system in active_os:
            os_text.setdefault(system, []).append(value)

    def add_markup(before: int, html: str) -> None:
        token = Token("docs_markup", "", 0)
        token.content = html
        extra.setdefault(before, []).append(token)

    def finish_visual(before: int) -> None:
        name = placements.pop(section["url"].partition("#")[2], None)
        if name is None or pictures is None:
            return
        path = f"{SCREENSHOT_DIR}/{name}.png"
        if path not in pictures:
            raise ValueError(f"{guide.source}: screenshot not found: {path}")
        details = SCREENSHOTS[name]
        add_markup(before, screenshot_figure(guide.route, pictures[path], details))
        add_search_text(details.caption)

    def finish_section() -> None:
        body = " ".join(" ".join(shared_text).split())
        by_os = {
            system: " ".join(" ".join(content).split())
            for system, content in os_text.items()
        }
        if body or section is not intro:
            sections.append({**section, "text": body, "os_text": by_os})
        shared_text.clear()
        os_text.clear()

    def rewrite_links(children: list[Token]) -> None:
        for child in children:
            if child.type in {"link_open", "image"}:
                attr = "href" if child.type == "link_open" else "src"
                parts = urlsplit(str(child.attrGet(attr)))
                if parts.path and not parts.scheme and not parts.netloc:
                    repo_path = posixpath.normpath(posixpath.join(
                        posixpath.dirname(guide.source), unquote(parts.path)
                    ))
                    if child.type == "image" and repo_path not in assets:
                        raise ValueError(f"{guide.source}: image is not in the docs asset list: {repo_path}")
                    destination = routes.get(repo_path) or assets.get(repo_path)
                    if destination:
                        path = relative_url(guide.route, destination)
                        href = urlunsplit(("", "", path, parts.query, parts.fragment))
                    else:
                        upstream = urlsplit(source_url(repo_path, ref))
                        href = urlunsplit((*upstream[:3], parts.query, parts.fragment))
                    child.attrSet(attr, href)
                    if child.type == "image" and pictures is not None and repo_path.startswith(f"{SCREENSHOT_DIR}/"):
                        if repo_path in pictures and (
                            guide.slug != "software-factory" or Path(repo_path).stem in WALKTHROUGH_SCREENSHOTS
                        ):
                            child.meta["picture"] = pictures[repo_path]
                        else:
                            child.meta["screenshot_link"] = href
                if child.type == "image":
                    child.attrSet("loading", "lazy")
                    child.attrSet("decoding", "async")
            if child.children:
                rewrite_links(child.children)

    for i, token in enumerate(tokens):
        if token.type == "docs_os_open":
            active_os = tuple(token.meta["operating_systems"])
            systems = " ".join(active_os)
            add_markup(i, f'<div data-doc-os="{systems}">\n')
            token.type = "docs_markup"
            token.content = ""
        elif token.type == "docs_os_close":
            add_markup(i, "</div>\n")
            active_os = None
            token.type = "docs_markup"
            token.content = ""
        elif token.type == "heading_open" and token.level == 0:
            level = int(token.tag[1])
            label = inline_text(tokens[i + 1].children or []).strip()
            slug = "".join(
                "-" if char == " " else char
                for char in label.lower()
                if char in " _-" or unicodedata.category(char)[0] in "LMN"
            ) or "section"
            candidate, suffix = slug, 1
            while candidate in ids:
                candidate = f"{slug}-{suffix}"
                suffix += 1
            ids.add(candidate)
            if level == 1 and removed_title is None:
                removed_title = i
                continue
            level = max(2, level)
            token.tag = tokens[i + 2].tag = f"h{level}"
            token.attrSet("id", candidate)
            finish_visual(i)
            finish_section()
            if scoped_section:
                add_markup(i, "</div>\n")
                scoped_section = False
            while audience_stack and audience_stack[-1][0] >= level:
                audience_stack.pop()
            parent_audience = audience_stack[-1][1] if audience_stack else guide.audience
            audience = audience_overrides.get(candidate, parent_audience)
            audience_stack.append((level, audience))
            headings.append(Heading(candidate, label, level, audience))
            section = {
                "title": guide.title, "heading": label, "url": f"{page_url}#{quote(candidate)}", "audience": audience,
            }
            if guide.audience == "shared" and audience != "shared" and token.level == 0:
                add_markup(i, f'<div class="docs-scoped-section" data-doc-audience="{audience}">\n')
                if audience != parent_audience:
                    add_markup(i + 3, f'<p class="docs-section-audience">{audience_badge(audience)}</p>\n')
                scoped_section = True
        elif token.type == "inline":
            children = token.children or []
            rewrite_links(children)
            if i != (removed_title + 1 if removed_title is not None else -1):
                add_search_text(inline_text(children))
            if (len(children) == 1 and children[0].type == "image" and
                    tokens[i - 1].type == "paragraph_open" and tokens[i + 1].type == "paragraph_close"):
                image = children[0]
                picture = image.meta.get("picture")
                screenshot_link = image.meta.get("screenshot_link")
                if screenshot_link is not None:
                    token.type = "docs_markup"
                    token.content = (
                        f'<a href="{escape(screenshot_link)}">View screenshot: {escape(inline_text(children))}</a>'
                    )
                elif picture is not None:
                    details = SCREENSHOTS.get(Path(picture.path).stem)
                    if details is not None:
                        tokens[i - 1].hidden = tokens[i + 1].hidden = True
                        token.type = "docs_markup"
                        token.content = screenshot_figure(guide.route, picture, details, inline_text(children))
                        add_search_text(details.caption)
        elif token.type in {"fence", "code_block"}:
            add_search_text(token.content)
            if token.info.strip() == "mermaid":
                diagram = (diagrams or {}).get(token.content)
                if diagram is not None:
                    src, alt, caption = diagram
                    token.type = "docs_markup"
                    token.content = (
                        '<figure class="docs-diagram">'
                        f'<img src="{escape(src)}" alt="{escape(alt)}" loading="lazy" decoding="async">'
                        f'<figcaption>{escape(caption)}</figcaption></figure>\n'
                    )
                else:
                    anchor = f"#{quote(headings[-1].id)}" if headings else ""
                    link = escape(source_url(guide.source, ref) + anchor)
                    add_markup(i + 1, f'<p class="diagram-link"><a href="{link}">View the rendered diagram on GitHub</a></p>\n')
        elif token.type == "paragraph_close" and token.level == 0:
            finish_visual(i + 1)

    finish_visual(len(tokens))
    finish_section()
    if scoped_section:
        add_markup(len(tokens), "</div>\n")
    if placements:
        raise ValueError(f"{guide.source}: screenshot sections missing: {', '.join(placements)}")
    if removed_title is not None:
        for i in range(removed_title, removed_title + 3):
            tokens[i].type = "docs_markup"
            tokens[i].content = ""
    md.renderer.rules["docs_markup"] = lambda tokens, i, *_: tokens[i].content
    with_visuals = [piece for i, token in enumerate(tokens) for piece in (*extra.get(i, []), token)]
    with_visuals.extend(extra.get(len(tokens), []))
    rendered = md.renderer.render(with_visuals, md.options, {})
    return rendered, headings, sections


def guide_groups(route: str, *, cards: bool) -> str:
    groups: dict[str, list[str]] = {}
    for guide in GUIDES:
        href = relative_url(route, guide.route)
        current = ' aria-current="page"' if guide.route == route else ""
        link = f'<a href="{href}"{current}>{escape(guide.title)}</a>'
        content = f'<h4>{link}</h4>{audience_badge(guide.audience)}<p>{escape(guide.description)}</p>' if cards else link
        entry = f'<li data-doc-audience="{guide.audience}">{content}</li>'
        groups.setdefault(guide.group, []).append(entry)

    heading_tag = "h3" if cards else "p"
    return "\n".join(
        f'<div><{heading_tag}>{escape(group)}</{heading_tag}><ul>{"".join(entries)}</ul></div>'
        for group, entries in groups.items()
    )


def docs_search_form(home: str, *, on_home: bool) -> str:
    prompt = "Try: review gates" if on_home else "Search every guide"
    context = "" if on_home else " docs-guide-search"
    return (
        f'<form class="docs-search{context}" role="search" action="{home}" hidden>'
        '<label for="docs-query">Search the docs</label>'
        '<div><input id="docs-query" name="q" type="search" required maxlength="120" '
        f'placeholder="{prompt}"><button class="button button-primary" type="submit">Search</button></div>'
        '</form>\n'
    )


START_HERE = """
<section class="docs-start" aria-labelledby="docs-start-title">
  <h2 id="docs-start-title">Start here</h2>
  <ul>
    <li data-doc-audience="app">
      <span class="docs-audience">App (UI)</span>
      <h3><a href="app/index.html#servers-and-sign-in">Connect the app <span aria-hidden="true">→</span></a></h3>
      <p>Have a server URL? Add it in the app. No server yet? <a href="demo/index.html">Try the demo</a>.</p>
    </li>
    <li data-doc-audience="cli">
      <span class="docs-audience">CLI</span>
      <h3><a href="install/index.html#install">Install the CLI <span aria-hidden="true">→</span></a></h3>
      <p>Install <code>sted</code> and <a href="install/index.html#quick-start">run your first build</a>.</p>
    </li>
    <li data-doc-audience="shared">
      <span class="docs-audience">Shared</span>
      <h3><a href="workflow-reference/index.html#where-workflows-live">Configure a workflow <span aria-hidden="true">→</span></a></h3>
      <p>Find workflow files, edit YAML, or review the built-in options.</p>
    </li>
  </ul>
</section>
"""


def build_docs(source: Path, ref: str, output: Path, canonical: str) -> list[str]:
    docs_dir = output / "docs"
    docs_dir.mkdir()
    template = Template((ROOT / "scripts/docs_page.html").read_text(encoding="utf-8"))
    routes = {guide.source: guide.route for guide in GUIDES}
    assets = {"docs/openapi.json": "docs/openapi.json"}
    pictures = {}
    for path in sorted((source / SCREENSHOT_DIR).glob("*.png")):
        name = path.relative_to(source).as_posix()
        assets[name] = name
    for repo_path, site_path in assets.items():
        target = output / site_path
        target.parent.mkdir(parents=True, exist_ok=True)
        copy2(source / repo_path, target)
        if repo_path.startswith(f"{SCREENSHOT_DIR}/") and Path(repo_path).stem in SCREENSHOTS:
            pictures[repo_path] = prepare_picture(site_path, output)

    def write_page(route: str, title: str, description: str, content: str, *, guide: Guide | None = None) -> None:
        search = guide is None
        root = ".." if search else "../.."
        home = relative_url(route, "docs/")
        breadcrumb = '<p class="eyebrow section-label">Stedra documentation</p>' if guide is None else (
            f'<nav class="docs-crumb" aria-label="Breadcrumb"><a href="{home}">Docs</a>'
            f'<span aria-hidden="true">/</span><span>{escape(guide.group)}</span></nav>'
        )
        html = template.substitute(
            title=escape(title), description=escape(description), canonical=escape(canonical + route),
            root=root, docs_home=home, side_nav=guide_groups(route, cards=False),
            guide_class="" if search else " docs-guide",
            breadcrumb=breadcrumb, search_form=docs_search_form(home, on_home=search),
            guide_badge=f"\n        {audience_badge(guide.audience)}" if guide is not None else "",
            search_script='\n  <script src="./search.js" defer></script>' if search else "",
            content=content,
        )
        destination = output / route
        destination.mkdir(exist_ok=True)
        (destination / "index.html").write_text(html, encoding="utf-8")

    search_results = (
        '<div class="docs-search-output" aria-label="Search results">'
        '<p role="status" id="search-status"></p><ol class="search-results" id="search-results"></ol></div>'
    )
    write_page(
        "docs/", "Documentation",
        "Start with the app or CLI. Find detailed references for configuration, workflows, the API, and deployment.",
        search_results + START_HERE + '<section class="docs-all" aria-labelledby="docs-all-title">'
        '<h2 id="docs-all-title">Browse all guides</h2>'
        f'<div class="docs-catalogue">{guide_groups("docs/", cards=True)}</div></section>',
    )
    index = []
    old_questions_link = "[the Intention Foundation questions file](intention.md#the-questions-file)"
    for guide in GUIDES:
        markdown = ((ROOT if guide.site_owned else source) / guide.source).read_text(encoding="utf-8")
        if guide.slug == "workflow-reference" and old_questions_link in markdown:
            schemas = sorted(source.glob("src/*/runner/questionnaire.py"))
            if len(schemas) != 1:
                raise ValueError(f"{guide.source}: expected one upstream workflow questionnaire schema")
            schema = schemas[0].relative_to(source).as_posix()
            markdown = markdown.replace(
                old_questions_link, f"[the workflow questionnaire schema](../{schema})",
            )
        if guide.slug == "api":
            # The app and CLI guides link to this paragraph as a section.
            markdown = markdown.replace(
                "\n**Project backlog integrations.** ", "\n### Project backlog integrations\n\n", 1
            ).replace("\n**Sample test matrix.** ", "\n### Sample test matrix\n\n", 1)
        if guide.slug in {"api", "app", "cli"}:
            # Only the pre-rename prefix is rejected.
            for lead in ("Previously saved", "Existing"):
                markdown = markdown.replace(
                    f"{lead} `STEDRA_INTEGRATION_` references are not",
                    f"{lead} `COMPOSE_INTEGRATION_` references are not",
                )
        diagrams = render_mermaid_diagrams(markdown, guide, output)
        rendered, headings, sections = render_guide(
            markdown, guide, routes, assets, ref, pictures=pictures, diagrams=diagrams,
        )
        toc_links = []
        for heading in headings:
            subsection = guide.slug == "workflow-reference" and heading.id in {"step-types", "step-outputs"}
            if heading.level != 2 and not subsection:
                continue
            audience = f' data-doc-audience="{heading.audience}"' if guide.audience == "shared" else ""
            indent = ' class="docs-toc-subsection"' if subsection else ""
            toc_links.append(
                f'<li{audience}{indent}><a href="#{quote(heading.id)}">{escape(heading.text)}</a></li>'
            )
        links = "".join(toc_links)
        toc = (
            '<details class="docs-toc" open><summary>On this page</summary>'
            f'<nav aria-label="On this page"><ul>{links}</ul></nav></details>'
        ) if links else ""
        source_link = ""
        if not guide.site_owned:
            origin = escape(source_url(guide.source, ref))
            source_link = f'<a href="{origin}">View source on GitHub ↗</a>'
        actions = (
            '<nav class="docs-actions" aria-label="Guide links">'
            f'<a href="#main">Back to top ↑</a><a href="../index.html">All guides</a>{source_link}</nav>'
        )
        write_page(guide.route, guide.title, guide.description,
                   f'{toc}<div class="docs-reading"><article class="docs-content">{rendered}</article>{actions}</div>',
                   guide=guide)
        index.extend(sections)

    (docs_dir / "search-index.js").write_text(
        "globalThis.stedraDocsIndex = " + json.dumps(index, separators=(",", ":")) + ";\n",
        encoding="utf-8",
    )
    for name in ("docs.css", "search.js", "docs-view.js", "image-viewer.js"):
        copy2(ROOT / "docs" / name, docs_dir / name)
    return ["docs/", *(guide.route for guide in GUIDES)]
