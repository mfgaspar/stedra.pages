# Homepage Messaging Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Reposition Stedra's homepage around human direction, verifiable work, traceability, cost awareness, project guidance, and coding-agent choice.

**Architecture:** Keep the existing static HTML/CSS site. Replace the hero lead, insert six numbered benefit cards after the supported-engine strip, and retain the current four-stage workflow and later homepage sections. Use a focused standard-library `unittest` file for copy order and claim boundaries, then build and publish from a clean source revision.

**Tech Stack:** HTML, CSS, Python `unittest`, `scripts/build_pages.py`, GitHub Pages.

**Spec:** `docs/superpowers/specs/2026-12-22-homepage-messaging-design.md`

## Global Constraints

- Use the exact lead: “You set the direction and the gates. Agents do the work in between.”
- Keep the six benefit cards in the supplied order and keep the existing four workflow stages.
- Say that configured gates pause for a decision; do not imply every run waits for approval.
- Scope Critical/High findings pausing at a human gate to the primary built-in feature workflows.
- Say that `max_cost_usd` enforcement is supported for Claude Code and GitHub Copilot, not every engine.
- Do not publish survey statistics until their original sources are verified.
- Keep website source, documentation, build scripts, and tests in `mfgaspar/stedra.pages` `main`; publish generated static files only to the root of `mfgaspar/stedra` `pages`, without force-pushing.
- Preserve unrelated in-progress image-viewer and marketing changes; do not stage or publish them with this task.

## Review Focus

- **A configured gate is mistaken for a universal approval stop:** pin the configured-gates wording in `test_homepage_claims_are_scoped`.
- **Custom workflows are implied to have the built-in Critical/High review gate:** pin the primary-built-in-workflow qualifier in `test_homepage_claims_are_scoped`.
- **Cost caps are implied to work for all five engines:** pin the Claude Code and Copilot limitation in `test_homepage_claims_are_scoped`.
- **The supplied lead or six-benefit ranking is lost, or the existing workflow stages disappear:** pin the lead in `test_homepage_uses_approved_lead` and the order/stages in `test_benefit_cards_keep_order_and_workflow_stages`.
- **Unverified survey statistics or a narrow-screen overflow reaches the published homepage:** pin the absence of survey names/figures in `test_homepage_omits_unverified_survey_statistics` and check mobile layout in a browser.

---

### Task 1: Add the homepage positioning and benefit cards

**Files:**
- Modify: `index.html`
- Modify: `styles.css`
- Create: `tests/test_homepage_messaging.py`
- Include: `docs/superpowers/specs/2026-12-22-homepage-messaging-design.md`
- Include: `docs/superpowers/plans/2026-12-22-homepage-messaging.md`

**Interfaces:**
- Consumes: the approved design's exact lead, six card headings, claim limits, and placement.
- Produces: an ordered `<ol class="benefit-grid">` in a section with `id="benefits"`, plus responsive styles and focused copy tests.

- [ ] **Step 1: Write the failing copy and order tests** in `tests/test_homepage_messaging.py`.

```python
from pathlib import Path
import unittest


class HomepageMessagingTests(unittest.TestCase):
    def setUp(self):
        self.homepage = (Path(__file__).resolve().parents[1] / "index.html").read_text()
        self.benefits = self.homepage.split('id="benefits"', 1)[1].split("</section>", 1)[0]

    def test_homepage_uses_approved_lead(self):
        self.assertIn("You set the direction and the gates. Agents do the work in between.", self.homepage)

    def test_benefit_cards_keep_order_and_workflow_stages(self):
        headings = [
            "Step in where your judgment counts",
            "Done means checked against the spec",
            "See what the agent did, and who approved it",
            "Know what each feature cost",
            "Explain your project once",
            "Change the agent. Keep the workflow.",
        ]
        positions = [self.benefits.index(heading) for heading in headings]
        self.assertEqual(positions, sorted(positions))
        self.assertEqual(self.benefits.count('class="benefit-card"'), 6)
        workflow_headings = ["Set the intention", "Describe the work", "Run with gates", "Inspect the result"]
        workflow_positions = [self.homepage.index(heading) for heading in workflow_headings]
        self.assertEqual(workflow_positions, sorted(workflow_positions))
        self.assertLess(self.homepage.index('id="benefits"'), self.homepage.index('id="workflow"'))

    def test_homepage_claims_are_scoped(self):
        self.assertIn("gates you configure", self.benefits)
        self.assertIn("primary built-in feature workflows", self.benefits)
        self.assertIn("Critical or High", self.benefits)
        self.assertIn("Claude Code and GitHub Copilot", self.benefits)

    def test_homepage_omits_unverified_survey_statistics(self):
        self.assertNotIn("Stack Overflow", self.homepage)
        self.assertNotIn("Retool", self.homepage)
        self.assertNotIn("survey", self.homepage.lower())
        self.assertNotIn("%", self.homepage)
```

Do not add a parsing dependency.

- [ ] **Step 2: Run the focused tests and verify the new tests fail** because the approved lead and six ordered benefit cards are not present yet.

Run: `.venv/bin/python -m unittest discover -s tests -p 'test_homepage_messaging.py' -v`

Expected: the new copy/order assertions fail against the current homepage.

- [ ] **Step 3: Update `index.html`** with the exact approved H1 and this concise hero paragraph: `Choose where you want to review. Stedra runs the work between those gates and records the steps, changes, and reported cost.` Add a six-item numbered benefit section after the engines strip and before the existing workflow section. Use `<li class="benefit-card">` for each of the six items. Keep the existing four workflow stages, app section, quickstart, FAQs, and navigation. Use these card headings in order:
  1. `Step in where your judgment counts`
  2. `Done means checked against the spec`
  3. `See what the agent did, and who approved it`
  4. `Know what each feature cost`
  5. `Explain your project once`
  6. `Change the agent. Keep the workflow.`

  Add the section heading `What you get with Stedra` and use these concise descriptions: “At gates you configure, runs pause for your decision”; “Primary built-in feature workflows check work against its spec, plan, and tasks; Critical or High review findings pause for a human decision”; “Trace steps and changed files; filter gate decisions by person in the audit trail”; “Track reported cost by feature; enforced run limits are supported for Claude Code and GitHub Copilot”; “Turn project decisions into guidance agents can use”; and “Use one workflow with five coding agents, choosing engines and models per step.” Keep the already published harness/model callout and the separate shell-test explanation in workflow documentation.

- [ ] **Step 4: Align SEO metadata** with the approved lead and verified capabilities. Use `Set review gates, verify primary feature workflows against their specs, trace changes and gate decisions, and track reported feature costs across five coding agents.` for the meta description, Open Graph description, and SoftwareApplication description. Set the Open Graph title to `Stedra — You set the direction and the gates`. Retain the existing page title and schema type; do not include survey figures or universal-approval/cost-cap claims.

- [ ] **Step 5: Add responsive card styles** in `styles.css` for a three-column desktop grid, two columns at tablet widths, and one column at the existing narrow-screen breakpoint. Keep card text readable, preserve 01–06 reading order, and avoid horizontal overflow.

- [ ] **Step 6: Run the focused homepage tests** in the working tree.

Run: `.venv/bin/python -m unittest discover -s tests -p 'test_homepage_messaging.py' -v`

Expected: PASS.

Run: `git diff --check`

Expected: no whitespace errors.

- [ ] **Step 7: Verify the layout in a browser** at 1440px and 390px. Confirm the new cards follow the engines strip, precede the four-stage workflow, remain in 01–06 order, and produce no horizontal page overflow.

- [ ] **Step 8: Commit the website source changes** to this repository's `main`, including only the messaging hunks in shared `index.html` and `styles.css`, the new focused test, the approved design, and this plan. Leave all unrelated staged or unstaged work untouched. Include the required co-author trailer.

### Task 2: Build and publish the refreshed static site

**Files:**
- Generate: static output from `scripts/build_pages.py`
- Publish: generated files only to `mfgaspar/stedra` branch `pages`

**Interfaces:**
- Consumes: the Task 1 source commit, passing site checks, canonical base URL `https://mfgaspar.github.io/stedra/`, and a clean checkout of public `mfgaspar/stedra` `main` for imported documentation.
- Produces: a static-only artifact at the root of `pages` with the new homepage copy and existing documentation.

- [ ] **Step 1: Create a clean detached worktree** at the Task 1 commit so unrelated working-tree edits are excluded:

Run: `git worktree add --detach /tmp/stedra-homepage-messaging-build HEAD`

Expected: the new worktree is clean at the homepage-messaging source commit.

- [ ] **Step 2: Refresh or clone a clean checkout** of public Stedra `main` as `.upstream` inside that worktree. If absent, run `git clone --depth 1 https://github.com/mfgaspar/stedra.git .upstream`; if present, fast-forward it from `origin main`. Confirm it is clean and on public `main`.

- [ ] **Step 3: Run the full site tests** from the clean detached worktree, using the existing virtualenv from the source checkout.

Run: `cd /tmp/stedra-homepage-messaging-build && /Users/gaspar/Workspace/hitachi/compose.build.automate.site/.venv/bin/python -m unittest discover -s tests -v`

Expected: PASS.

- [ ] **Step 4: Build into a new output directory** from the clean detached worktree:

```bash
cd /tmp/stedra-homepage-messaging-build
/Users/gaspar/Workspace/hitachi/compose.build.automate.site/.venv/bin/python scripts/build_pages.py \
  --base-url https://mfgaspar.github.io/stedra/ \
  --output /tmp/stedra-homepage-messaging-artifact \
  --docs-source .upstream \
  --docs-ref "$(git -C .upstream rev-parse HEAD)"
```

Expected: the build completes into the new artifact directory.

- [ ] **Step 5: Inspect the artifact** for the approved lead, six ordered cards, SEO descriptions, the retained four-stage workflow, and the imported workflow-reference example. Confirm the artifact contains only generated static-site files.

- [ ] **Step 6: Refresh and inspect `mfgaspar/stedra` `pages`** before publishing. Confirm it remains static-only at the root and compare its tracked file list with the artifact; preserve the branch's existing history and do not force-push.

- [ ] **Step 7: Replace the inspected Pages artifact with the generated files**, commit the static output to `pages` with the required co-author trailer, and push normally. Do not publish website source, tests, plans, or documentation source files to that branch.

- [ ] **Step 8: Verify the Pages push** by checking the remote branch commit and file list, waiting for the GitHub Pages deployment to complete, and confirming the live homepage and metadata show the new message.

- [ ] **Step 9: Remove only the temporary build output and detached worktree** created for this task.
