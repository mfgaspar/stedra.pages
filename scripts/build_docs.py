import hashlib
import json
import os
import posixpath
import re
import subprocess
import tempfile
import unicodedata
from concurrent.futures import ThreadPoolExecutor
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
AUDIENCE_LABELS = {"app": "App", "cli": "CLI"}
OPERATING_SYSTEMS = {"windows", "macos", "linux"}
MERMAID_ALT_TEXT = {
    ("install", "Install Stedra"): (
        "You use the terminal or the Stedra app. Both talk to Stedra, which drives your coding agent in your Git repository."
    ),
    ("first-build", "Your first build"): (
        "You describe the change, Stedra writes a spec, and you review it. Once approved, Stedra plans, "
        "builds and checks the work, which ends finished on a branch."
    ),
    ("review", "Answer a review"): (
        "The run waits while you read what it did and decide. Approving continues it; rejecting stops "
        "it or does what the workflow says."
    ),
    ("review", "Get your changes"): (
        "Complete work becomes a pull request when the project is connected to GitHub. Otherwise it joins "
        "your local main branch, or waits on its own branch if main has changed."
    ),
    ("coding-agents", "Choose your coding agent"): (
        "Install the agent, sign in where the work runs, check it with sted check, then choose it in "
        "the app or the CLI configuration."
    ),
    ("app", "How the app connects"): (
        "Web and desktop apps connect to the Stedra server, which works with project "
        "repositories, workflows, and coding-agent execution."
    ),
    ("app", "From work item to review"): (
        "Open a project, create or import work, and run a workflow. At a gate you decide and the run "
        "continues; at the end you inspect the result."
    ),
    ("app", "Servers and sign-in"): (
        "The app asks the server for its sign-in details, you sign in through Dex, and the app sends "
        "the id token with each request."
    ),
    ("app", "Set up a project"): (
        "Register the repository, build its Intention and Foundation, configure the backlog, then launch."
    ),
    ("app", "The project dashboard"): (
        "Work items move from pending or queued to running, then to needs attention, stopped, "
        "completed, blocked or buggy. A decision or retry sets an item running again."
    ),
    ("app", "New work item"): (
        "Describe the idea, answer a few questions, and confirm the title and specification. Then "
        "add it as pending or start it now."
    ),
    ("app", "Choose the workflow and agent"): (
        "Agent settings from strongest to weakest: step, workflow, work item, project default, "
        "server default, then the first ready agent."
    ),
    ("app", "Backlog import"): (
        "Each selected issue is reviewed. Ready issues are imported, those needing discussion are "
        "clarified first, and failed checks can be retried."
    ),
    ("app", "Gate review"): (
        "The run pauses, you read the evidence and decide. Approving continues the run; rejecting "
        "aborts, skips or asks again."
    ),
    ("demo", "Try the demo"): (
        "You use the Stedra app, which talks to a demo server with two sample projects and a scripted agent."
    ),
    ("intention", "How a session works"): (
        "You describe the intention and answer the agent's questions while it updates documents. "
        "Publishing to main makes them available to later work."
    ),
    ("intention", "Publishing"): (
        "Publishing merges the session branch into local main when it merges cleanly; otherwise main "
        "is left untouched."
    ),
    ("software-factory", "What the factory does"): (
        "Set project guidance, describe the work, run a workflow, then review and learn. The cycle "
        "repeats for each feature or bug, and new decisions update the guidance."
    ),
    ("software-factory", "Architecture"): (
        "Stedra system map showing the web and desktop apps, CLI, server, workflow engine, "
        "coding agent, feature worktree, registered repositories, and store."
    ),
    ("custom-workflows", "Write your own workflow"): (
        "This guide in five steps: chain skills, add a gate, allow your tools, add hooks, and loop until tests pass."
    ),
    ("custom-workflows", "2. Add a review gate and a model"): (
        "After plan, the review gate either approves and continues to tasks and implement, or rejects and aborts."
    ),
    ("custom-workflows", "4. Add hooks"): (
        "before_implement runs npm ci, then implement, then after_implement runs tests and a checklist, "
        "then after_step runs the notification script."
    ),
    ("custom-workflows", "5. Loop until the tests pass"): (
        "The agent changes the code and tests run. Failures repeat the change up to four tries; "
        "passing ends as done, and still failing ends the run as failed."
    ),
    ("cli", "Runs"): (
        "A run starts running, then completes, pauses, fails or is aborted. Paused and failed runs can be resumed."
    ),
    ("cli", "Where completed work goes"): (
        "Every stopped run is committed on its branch. A completed run is reviewed as a pull request, "
        "fast-forwards the default branch, or prints the commands to merge."
    ),
    ("api", "Sign-in"): (
        "The client reads the server's issuer, gets an id token from Dex, and sends it to the server, "
        "which checks it against Dex's signing keys."
    ),
    ("api", "Work items"): (
        "Work-item statuses: pending, queued and started, then needs_attention, stopped, completed, blocked or buggy."
    ),
    ("api", "Capacity and the scheduler"): (
        "Queued automatic items start by priority and age when a slot is free. Running items hold a "
        "slot; paused and finished ones free it."
    ),
    ("api", "Example: a run with a review gate"): (
        "You start a run, see it paused at the review gate, approve the gate, and read the costs when it ends."
    ),
    ("workflow-reference", "gate — ask a human"): (
        "A gate gets its choice from an input, the terminal or a resume. Any choice but reject "
        "continues; reject aborts, skips or pauses again."
    ),
    ("workflow-reference", "Hooks"): (
        "Hook order: before_step, before the step's id, the step, after the step's id, then after_step."
    ),
    ("workflow-reference", "Engines and models"): (
        "Engine settings from strongest to weakest: step or hook, workflow, the run's choice, the "
        "configured default, then the first ready engine."
    ),
    ("workflow-reference", "Errors, pausing and resuming"): (
        "Run states: created, running, then completed, paused, failed or aborted. Paused and failed "
        "runs can be resumed or aborted."
    ),
    ("workflow-reference", "Built-in workflows"): (
        "The main steps of automated, full-cycle and bugfix, with the reviews where each can wait for a person."
    ),
    ("deploy", "Deploy the Stedra server"): (
        "Clients reach the server over HTTPS and sign in through Dex, backed by your identity provider. "
        "The server keeps its data in one volume and calls model providers and the Git host."
    ),
    ("deploy", "Rotating secrets"): (
        "Create the new value, update the secret, restart, check a run, then revoke the old value."
    ),
    ("deploy", "Several servers, one Dex"): (
        "Two servers, each with its own data and token, share one Dex. The desktop app connects to both."
    ),
    ("secure-environment", "3. Architecture overview"): (
        "User devices and the isolated agent zone both connect to the server zone over a private tailnet; "
        "only the server zone reaches models, packages and Git."
    ),
    ("secure-environment", "Runner and job lifecycle"): (
        "A runner claims a job, starts a fresh sandbox, streams its work to the server and destroys the "
        "sandbox. A reviewer then approves or rejects."
    ),
    ("secure-environment", "7. Authentication and authorization"): (
        "A person passes the tailnet, then the Stedra sign-in, then a project role check before an audited action."
    ),
    ("secure-environment", "9. Rollout plan"): (
        "Three phases: private access and real sign-in, contain the agent on the server host, then a separate agent zone."
    ),
    ("troubleshooting", "Troubleshooting"): (
        "Start from what you see: nothing starts, nothing connects, work is waiting, or the result is "
        "missing, and go to the matching section."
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
class Diagram:
    src: str
    alt: str
    caption: str
    width: int = 0
    height: int = 0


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
    "new-project": Screenshot("New project", "Project setup form with its three stages at the top.",
                              "Point Stedra at a repository on the server, or give it a Git URL to clone."),
    "project-queue": Screenshot("Project dashboard", "Work item queue with status, stage, cost and one action per row.",
                                "Start at the top: items that need you come first, each with its next action."),
    "step-activity": Screenshot("Step activity", "The implement step's log above its changed files.",
                                "Select a step on the left to see what the agent did and which files it changed."),
    "run-history-traceability": Screenshot("Traceability", "A run's recorded events shown as JSON in a side panel.",
                                           "Every event of the run, in order. Copy it to keep or examine it elsewhere."),
    "integrations": Screenshot("Integrations", "A webhook connection marked Ready to import, with its field mapping.",
                               "Test a connection here before importing; only complete ones appear in the Import tab."),
    "audit": Screenshot("Audit trail", "Filters above a list of who did what, in which project.",
                        "Filter to a person, project or work item, then expand an entry for its details."),
    "project-settings": Screenshot("Project settings", "Test command, allowed tools, default engine and workflow choices.",
                                   "These defaults apply to every work item that doesn't choose its own."),
    "project-members": Screenshot("Members", "Two members with their roles, and the form to add another.",
                                  "Give each person the smallest role they need; the panel explains each one."),
    "server-settings": Screenshot("Server settings", "Server health, capacity, and the projects it holds.",
                                  "Capacity shows the slots in use and how many runs may be active at once."),
    "in-app-documentation": Screenshot("In-app handbook", "Handbook topics beside the Getting started guide.",
                                       "Choose a topic on the left; start with the quickstart if you are new."),
    "mobile-companion": Screenshot("On a phone", "Projects overview and a project's queue at phone width.",
                                   "The overview and queue at phone width, with what needs you first."),
    "workflows": Screenshot("Workflow editor", "Read-only graph preview beside editable YAML and the step inspector.",
                             "Edit the YAML in Split view; use the graph and step inspector to check how the server interprets it."),
}

GUIDE_SCREENSHOTS = {
    "app": {
        "servers-and-sign-in": "connect",
        "projects-and-dashboard": "projects",
        "set-up-a-project": "new-project",
        "the-project-dashboard": "project-queue",
        "new-work-item": "new-work-item",
        "backlog-import": "upstream-import",
        "backlog-integrations": "integrations",
        "intention-and-foundation": "intention-foundation",
        "run-details": "run-details",
        "step-activity": "step-activity",
        "traceability": "run-history-traceability",
        "gate-review": "review-gate",
        "workflows": "workflows",
        "audit-trail": "audit",
        "project-settings": "project-settings",
        "members": "project-members",
        "server-settings": "server-settings",
        "in-app-documentation": "in-app-documentation",
        "mobile-companion": "mobile-companion",
    },
    "install": {"connect-the-app-to-the-server": "connect"},
    "first-build": {"build-it-in-the-app": "new-work-item"},
    "review": {"follow-it-in-the-app": "run-details", "decide-in-the-app": "review-gate"},
    "coding-agents": {"choose-an-agent-in-the-app": "project-settings"},
    "demo": {"3-things-to-try": "project-queue"},
    "intention": {"document-guidance": "intention-foundation"},
    "troubleshooting": {
        "a-run-is-paused-or-failed": "review-gate",
        "imported-backlog-issues-do-not-appear": "integrations",
    },
    "workflow-reference": {"editing-and-publishing-in-stedra": "workflows"},
}

SECTION_AUDIENCES: dict[str, dict[str, Audience]] = {
    "coding-agents": {
        "choose-an-agent-in-the-app": "app",
        "set-the-default-for-cli-builds": "cli",
    },
    "install": {"use-the-app": "app"},
    "first-build": {
        "build-it-in-the-app": "app",
        "build-it-from-the-terminal": "cli",
    },
    "review": {
        "follow-it-in-the-app": "app",
        "follow-it-in-the-terminal": "cli",
        "decide-in-the-app": "app",
        "decide-in-the-terminal": "cli",
        "retry-in-the-app": "app",
        "retry-from-the-terminal": "cli",
    },
    "workflow-reference": {
        "editing-and-publishing-in-stedra": "app",
        "running-and-reporting": "cli",
    },
    "troubleshooting": {
        "sted-or-the-coding-agent-is-not-found": "cli",
        "the-app-cannot-connect-or-a-project-is-missing": "app",
        "a-work-item-will-not-start": "app",
        "imported-backlog-issues-do-not-appear": "app",
    },
}


# In reading order: get it working, use it, look things up, run it for others.
GUIDES = (
    Guide("Get started", "install", "docs/install.md", "Install Stedra",
          "Get Stedra and your coding agent ready on macOS, Linux or Windows.", site_owned=True),
    Guide("Get started", "first-build", "docs/first-build.md", "Your first build",
          "Go from a one-line idea to finished work, in the app or the terminal.", site_owned=True),
    Guide("Get started", "review", "docs/review.md", "Follow, review and merge",
          "See where a run is, answer its reviews, and bring the finished work into your project.", site_owned=True),
    Guide("Get started", "demo", "docs/demo.md", "Try the demo",
          "Explore the app with sample projects. No agent account, no cost.", site_owned=True, audience="app"),
    Guide("Get started", "software-factory", "docs/stedra.md", "How Stedra works",
          "What Stedra does, who it is for, and how its parts fit together."),
    Guide("Use Stedra", "app", "docs/app.md", "Desktop and web app",
          "Every screen of the app: projects, work items, runs, reviews and settings.", audience="app"),
    Guide("Use Stedra", "intention", "docs/intention.md", "Intention Foundation",
          "Talk your project's goals and rules through with an agent, so every later feature follows them.",
          audience="app"),
    Guide("Use Stedra", "coding-agents", "docs/coding-agents.md", "Choose your coding agent",
          "Set up Claude Code, GitHub Copilot, Cursor, OpenAI Codex or Google Antigravity, and pick the default.",
          site_owned=True),
    Guide("Use Stedra", "custom-workflows", "docs/custom-workflows.md", "Write your own workflow",
          "Build a workflow step by step: skills, reviews, hooks and test loops.", audience="cli"),
    Guide("Use Stedra", "troubleshooting", "docs/troubleshooting.md", "Troubleshooting",
          "Start from what you see and find the fix.", site_owned=True),
    Guide("Reference", "cli", "docs/cli.md", "CLI reference",
          "Every sted command, its options, and the configuration file.", audience="cli"),
    Guide("Reference", "workflow-reference", "docs/workflow-reference.md", "Workflow reference",
          "Built-in workflows, and every field, step type and hook you can use in your own."),
    Guide("Reference", "api", "docs/api.md", "HTTP API reference",
          "Authentication, endpoints, live events, and the downloadable OpenAPI definition."),
    Guide("Run a server", "deploy", "docs/deploy.md", "Deploy the Stedra server",
          "Run Stedra for a team with Docker Compose, Kubernetes or Helm."),
    Guide("Run a server", "secure-environment", "docs/secure-environment.md", "Secure environment architecture",
          "The proposed design for a protected server: threats, network, sandboxes and rollout."),
)

# Project files the guides mention, and the page that covers the same thing for a reader of the site.
SITE_PAGES = {
    "README.md": ("docs/install/", ""),
    "app/README.md": ("docs/install/", "use-the-app"),
    "app/dev/README.md": ("docs/demo/", ""),
}


def relative_url(from_route: str, to_route: str) -> str:
    target = f"{to_route}index.html" if to_route.endswith("/") else to_route
    return posixpath.relpath(target, from_route)


def source_url(path: str, ref: str) -> str:
    return f"{REPO}/blob/{quote(ref, safe='')}/{quote(path)}"


def audience_badge(audience: Audience) -> str:
    """Say who a guide or section is for, unless it is for everyone."""
    label = AUDIENCE_LABELS.get(audience)
    return f'<span class="docs-audience">{label}</span>' if label else ""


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
        f'<a href="{full_size}" data-image-viewer aria-label="Open full size: {escape(details.label)}">\n'
        '<picture>\n'
        f'<source type="image/webp" srcset="{srcset}" '
        'sizes="auto, (max-width: 730px) 90vw, (max-width: 1280px) 67vw, 930px">\n'
        f'<img src="{full_size}" alt="{escape(alt or details.alt)}" '
        f'width="{picture.width}" height="{picture.height}" loading="lazy" decoding="async">\n'
        '</picture>\n</a>\n'
        f'<figcaption><strong>{escape(details.label)}</strong> '
        f'<span class="docs-figure-label">Demo screenshot</span><br>{escape(details.caption)}</figcaption>\n'
        '</figure>\n'
    )


def inline_text(tokens: list[Token]) -> str:
    return "".join(
        inline_text(token.children) if token.children else
        token.content if token.type in {"text", "code_inline", "image"} else
        " " if token.type in {"softbreak", "hardbreak"} else ""
        for token in tokens
    )


def diagram_size(svg: str) -> tuple[int, int]:
    box = re.search(r'<svg\b[^>]*\bviewBox="[-\d.]+ [-\d.]+ ([\d.]+) ([\d.]+)"', svg)
    return (round(float(box[1])), round(float(box[2]))) if box else (0, 0)


def render_mermaid_diagrams(markdown: str, guide: Guide, output: Path) -> dict[str, Diagram]:
    tokens = MarkdownIt("commonmark", {"html": True}).enable(["table", "strikethrough"]).parse(markdown)
    fences = []
    heading = guide.title
    for index, token in enumerate(tokens):
        if token.type == "heading_open" and token.tag != "h1":
            heading = inline_text(tokens[index + 1].children or []).strip()
        elif token.type == "fence" and token.info.strip() == "mermaid":
            fences.append((heading, token.content))

    def render(fence: tuple[str, str]) -> Diagram:
        heading, content = fence
        digest = hashlib.sha256(content.encode("utf-8")).hexdigest()[:16]
        asset_path = f"docs/assets/diagrams/{guide.slug}-{digest}.svg"
        destination = output / asset_path
        destination.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="stedra-mermaid-") as temporary:
            source_path = Path(temporary) / "diagram.mmd"
            source_path.write_text(content, encoding="utf-8")
            try:
                command = ["npm", "exec", "--", "mmdc", "--quiet"]
                if os.environ.get("GITHUB_ACTIONS") == "true":
                    command.extend([
                        "--puppeteerConfigFile", str(ROOT / "scripts/puppeteer.json"),
                    ])
                command.extend([
                    "--input", str(source_path), "--output", str(destination),
                    "--configFile", str(ROOT / "scripts/mermaid.json"), "--backgroundColor", "transparent",
                ])
                result = subprocess.run(
                    command,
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
        svg = destination.read_text(encoding="utf-8")
        width, height = diagram_size(svg)
        if width:
            # Its own size, so the page can reserve the space and never blow a small diagram up.
            destination.write_text(
                re.sub(r'(<svg\b[^>]*?) width="100%"', rf'\1 width="{width}" height="{height}"', svg, count=1),
                encoding="utf-8",
            )
        return Diagram(
            relative_url(guide.route, asset_path),
            MERMAID_ALT_TEXT.get((guide.slug, heading), f"{heading} diagram"),
            heading, width, height,
        )

    # Each diagram starts its own headless browser, so only a few run at once.
    with ThreadPoolExecutor(max_workers=4) as pool:
        return {content: result for (_, content), result in zip(fences, pool.map(render, fences))}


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
    diagrams: dict[str, Diagram] | None = None,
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
                    page, section_id = SITE_PAGES.get(repo_path, ("", ""))
                    if page and page in routes.values():
                        href = relative_url(guide.route, page) + (f"#{section_id}" if section_id else "")
                    elif destination:
                        path = relative_url(guide.route, destination)
                        href = urlunsplit(("", "", path, parts.query, parts.fragment))
                    else:
                        upstream = urlsplit(source_url(repo_path, ref))
                        href = urlunsplit((*upstream[:3], parts.query, parts.fragment))
                    child.attrSet(attr, href)
                    if child.type == "image" and pictures is not None and repo_path.startswith(f"{SCREENSHOT_DIR}/"):
                        if repo_path in pictures:
                            child.meta["picture"] = pictures[repo_path]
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
                if picture is not None:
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
                    src, caption = diagram.src, diagram.caption
                    size = f' width="{diagram.width}" height="{diagram.height}"' if diagram.width else ""
                    token.type = "docs_markup"
                    token.content = (
                        '<figure class="docs-diagram">'
                        f'<a href="{escape(src)}" data-image-viewer aria-label="Enlarge diagram: {escape(caption)}">'
                        f'<img src="{escape(src)}" alt="{escape(diagram.alt)}"{size} loading="lazy" decoding="async"></a>'
                        f'<figcaption>{escape(caption)}</figcaption></figure>\n'
                    )
                else:
                    anchor = f"#{quote(headings[-1].id)}" if headings else ""
                    link = escape(source_url(guide.source, ref) + anchor)
                    add_markup(i + 1, f'<p class="diagram-link"><a href="{link}">View the rendered diagram on GitHub</a></p>\n')
        elif token.type == "paragraph_close" and token.level == 0:
            # Steps come before the picture of where they lead.
            if i + 1 == len(tokens) or tokens[i + 1].type != "ordered_list_open":
                finish_visual(i + 1)
        elif token.type == "ordered_list_close" and token.level == 0:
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
        tag = "" if cards or guide.audience == "shared" else (
            f' <span class="docs-tag">{"App" if guide.audience == "app" else "CLI"}</span>'
        )
        link = f'<a href="{href}"{current}>{escape(guide.title)}{tag}</a>'
        content = f'<h4>{link}</h4>{audience_badge(guide.audience)}<p>{escape(guide.description)}</p>' if cards else link
        # The sidebar always lists every guide, so the one being read never disappears from it.
        entry = f'<li data-doc-audience="{guide.audience}">{content}</li>' if cards else f"<li>{content}</li>"
        groups.setdefault(guide.group, []).append(entry)

    heading_tag = "h3" if cards else "p"
    return "\n".join(
        f'<div><{heading_tag}>{escape(group)}</{heading_tag}><ul>{"".join(entries)}</ul></div>'
        for group, entries in groups.items()
    )


def outline(headings: list[Heading], guide: Guide) -> str:
    """Sections, each holding its subsections; the page opens the one being read."""
    entries: list[tuple[str, list[str]]] = []
    for heading in headings:
        audience = f' data-doc-audience="{heading.audience}"' if guide.audience == "shared" else ""
        entry = f'<li{audience}><a href="#{quote(heading.id)}">{escape(heading.text)}</a>'
        if heading.level == 2:
            entries.append((entry, []))
        elif heading.level == 3 and entries:
            entries[-1][1].append(f"{entry}</li>")
    return "".join(
        entry + (f'<ul>{"".join(children)}</ul>' if children else "") + "</li>" for entry, children in entries
    )


def guide_steps(guide: Guide) -> str:
    position = GUIDES.index(guide)
    steps = []
    for label, side, index in (("Previous", "prev", position - 1), ("Next", "next", position + 1)):
        if 0 <= index < len(GUIDES):
            other = GUIDES[index]
            steps.append(
                f'<a class="docs-step docs-step-{side}" rel="{side}" href="{relative_url(guide.route, other.route)}">'
                f'<span>{label}</span><strong>{escape(other.title)}</strong></a>'
            )
    return f'<nav class="docs-steps" aria-label="Previous and next guide">{"".join(steps)}</nav>'


def filter_choice(name: str, legend: str, options: tuple[tuple[str, str], ...]) -> str:
    choices = "".join(
        f'<label><input type="radio" name="docs-{name}" value="{value}"{" checked" if value == "all" else ""}>'
        f"<span>{label}</span></label>" for value, label in options
    )
    return f'<fieldset class="docs-{name}" hidden><legend>{legend}</legend><div>{choices}</div></fieldset>'


def docs_filters(rendered: str | None, headings: list[Heading], guide: Guide | None) -> str:
    """Offer a choice only where every option changes what the page shows."""
    choices = []
    audiences = {heading.audience for heading in headings}
    if guide is None or (guide.audience == "shared" and {"app", "cli"} <= audiences):
        legend = "Show guides for" if guide is None else "Show instructions for"
        choices.append(filter_choice("view", legend, (("all", "All"), ("app", "App"), ("cli", "CLI"))))
    if rendered is not None and "data-doc-os=" in rendered:
        choices.append(filter_choice("os", "Your system", (
            ("all", "All"), ("windows", "Windows"), ("macos", "macOS"), ("linux", "Linux"),
        )))
    if not choices:
        return ""
    return (
        f'<div class="docs-filters">{"".join(choices)}</div>'
        '<p class="docs-filter-note" hidden><span role="status"></span> <button type="button">Show all</button></p>'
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
  <ol>
    <li>
      <h3><a href="install/index.html">Install Stedra <span aria-hidden="true">→</span></a></h3>
      <p>Get it running with the coding agent you already use.</p>
    </li>
    <li>
      <h3><a href="first-build/index.html">Run your first build <span aria-hidden="true">→</span></a></h3>
      <p>Describe a change, confirm the spec, get finished work.</p>
    </li>
    <li>
      <h3><a href="review/index.html">Review and merge <span aria-hidden="true">→</span></a></h3>
      <p>See what was done and bring it into your project.</p>
    </li>
  </ol>
  <p class="docs-start-more">Just looking? <a href="demo/index.html">Try the demo</a> with sample projects, or read <a href="software-factory/index.html">how Stedra works</a>.</p>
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

    def write_page(route: str, title: str, description: str, content: str, *,
                   guide: Guide | None = None, filters: str = "") -> None:
        search = guide is None
        root = ".." if search else "../.."
        home = relative_url(route, "docs/")
        breadcrumb = "" if guide is None else (
            f'<nav class="docs-crumb" aria-label="Breadcrumb"><a href="{home}">Docs</a>'
            f'<span aria-hidden="true">/</span><span>{escape(guide.group)}</span></nav>'
        )
        html = template.substitute(
            title=escape(title), description=escape(description), canonical=escape(canonical + route),
            social_image=escape(canonical + "assets/stedra_github_social_preview.png"),
            social_alt=escape("Stedra social preview: reliable AI coding, human on the loop."),
            root=root, docs_home=home, side_nav=guide_groups(route, cards=False),
            guide_class="" if search else " docs-guide",
            breadcrumb=breadcrumb, search_form=docs_search_form(home, on_home=search),
            guide_badge=f"\n        {audience_badge(guide.audience)}" if guide is not None else "",
            search_script='\n  <script src="./search.js" defer></script>' if search else "",
            content=content, filters=filters,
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
        "Install Stedra, run your first build, and look up the details when you need them.",
        search_results + START_HERE + '<section class="docs-all" aria-labelledby="docs-all-title">'
        '<h2 id="docs-all-title">Browse all guides</h2>'
        f'<div class="docs-catalogue">{guide_groups("docs/", cards=True)}</div></section>',
        filters=docs_filters(None, [], None),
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
        links = outline(headings, guide)
        toc = (
            '<details class="docs-toc" open><summary>On this page</summary>'
            f'<nav aria-label="On this page"><ul>{links}</ul></nav></details>'
        ) if links else ""
        source_link = ""
        if not guide.site_owned:
            origin = escape(source_url(guide.source, ref))
            source_link = f'<a href="{origin}">View source on GitHub ↗</a>'
        actions = guide_steps(guide) + (
            '<nav class="docs-actions" aria-label="Guide links">'
            f'<a href="../index.html">All guides</a>{source_link}</nav>'
        )
        write_page(guide.route, guide.title, guide.description,
                   f'{toc}<div class="docs-reading"><article class="docs-content">{rendered}</article>{actions}</div>',
                   guide=guide, filters=docs_filters(rendered, headings, guide))
        index.extend(sections)

    (docs_dir / "search-index.js").write_text(
        "globalThis.stedraDocsIndex = " + json.dumps(index, separators=(",", ":")) + ";\n",
        encoding="utf-8",
    )
    for name in ("docs.css", "search.js", "docs-view.js", "image-viewer.js", "reading.js"):
        copy2(ROOT / "docs" / name, docs_dir / name)
    return ["docs/", *(guide.route for guide in GUIDES)]
