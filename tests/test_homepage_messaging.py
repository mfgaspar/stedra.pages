from pathlib import Path
import re
import unittest


class HomepageMessagingTests(unittest.TestCase):
    def setUp(self):
        root = Path(__file__).resolve().parents[1]
        self.homepage = (root / "index.html").read_text()
        self.styles = (root / "styles.css").read_text()
        benefits_start = self.homepage.find('id="benefits"')
        self.benefits = (
            self.homepage[benefits_start:].split("</section>", 1)[0]
            if benefits_start >= 0
            else ""
        )

    def test_homepage_uses_approved_lead(self):
        self.assertIn(
            "You set the direction and the gates. Agents do the work in between.",
            self.homepage,
        )

    def test_benefit_cards_keep_order_and_workflow_stages(self):
        self.assertIn(
            '<p class="eyebrow section-label"><span>04</span> Benefits</p>',
            self.benefits,
        )
        self.assertIn(
            '<p class="eyebrow section-label"><span>05</span> Frequently asked</p>',
            self.homepage,
        )

        headings = [
            "Step in where your judgment counts",
            "Done means checked against the spec",
            "See what the agent did, and who approved it",
            "Know what each feature cost",
            "Explain your project once",
            "Change the agent. Keep the workflow.",
        ]
        for heading in headings:
            self.assertIn(heading, self.benefits)
        positions = [self.benefits.index(heading) for heading in headings]
        self.assertEqual(positions, sorted(positions))
        self.assertEqual(self.benefits.count('class="benefit-card"'), 6)

        workflow_headings = [
            "Set the intention",
            "Describe the work",
            "Run with gates",
            "Inspect the result",
        ]
        workflow_positions = [self.homepage.index(heading) for heading in workflow_headings]
        self.assertEqual(workflow_positions, sorted(workflow_positions))
        workflow_start = self.homepage.index('id="workflow"')
        quickstart_start = self.homepage.index('id="quickstart"')
        quickstart_end = self.homepage.index("</section>", quickstart_start)
        benefits_start = self.homepage.index('id="benefits"')
        benefits_end = self.homepage.index("</section>", benefits_start)
        faq_heading = self.homepage.index('id="faq-title"')
        self.assertLess(workflow_start, quickstart_start)
        self.assertLess(quickstart_end, benefits_start)
        self.assertLess(benefits_end, faq_heading)

    def test_benefit_cards_include_accessible_flip_faces(self):
        cards = self.benefits.split('<li class="benefit-card" data-flipped="false">')[1:]
        self.assertEqual(len(cards), 6)

        topics = [
            ("single agent can", "Configure gates"),
            ("feature workflows", "Critical or High"),
            ("run record", "gate decisions"),
            ("reported model", "Claude Code and GitHub Copilot"),
            ("Single-agent sessions", "reusable project"),
            ("single engine", "engines and models per step"),
        ]
        for index, (card, topic) in enumerate(zip(cards, topics), start=1):
            back_id = f"benefit-back-{index:02}"
            self.assertIn('<div class="benefit-front" aria-hidden="false">', card)
            self.assertIn(
                f'<div class="benefit-back" id="{back_id}" aria-hidden="true">',
                card,
            )
            self.assertIn(
                f'<button class="benefit-flip" type="button" '
                f'aria-expanded="false" aria-controls="{back_id}">Why this helps</button>',
                card,
            )
            self.assertIn(
                '<h3 class="benefit-back-title">Why this helps</h3>',
                card,
            )
            self.assertNotIn('<details class="benefit-details">', card)
            detail_text = re.sub(r"<[^>]+>", " ", card)
            for phrase in topic:
                self.assertIn(phrase, detail_text)
            self.assertNotRegex(
                detail_text,
                r"(single agent|single harness|one agent|one harness).{0,80}"
                r"(cannot|can't|doesn't|never)",
            )

    def test_benefit_front_descriptions_are_concise(self):
        cards = self.benefits.split('<li class="benefit-card" data-flipped="false">')[1:]

        for card in cards:
            match = re.search(
                r'<div class="benefit-front" aria-hidden="false">.*?<p>(.*?)</p>',
                card,
                re.DOTALL,
            )
            self.assertIsNotNone(match)
            text = re.sub(r"<[^>]+>", "", match.group(1)).strip()
            self.assertLessEqual(len(text), 100)

    def test_benefit_cards_share_uniform_grid_rows(self):
        grid_start = self.styles.index(".benefit-grid {")
        grid_end = self.styles.index("}", grid_start)
        grid_styles = self.styles[grid_start:grid_end]

        self.assertIn("grid-auto-rows: 1fr;", grid_styles)

    def test_benefit_cards_use_two_dimensional_face_transitions(self):
        benefit_start = self.styles.index(".benefit-card {")
        section_start = self.styles.index(".section {", benefit_start)
        benefit_styles = self.styles[benefit_start:section_start]

        self.assertNotIn("perspective:", benefit_styles)
        self.assertNotIn("rotateY(", benefit_styles)
        self.assertIn("opacity", benefit_styles)
        self.assertIn("translateY(", benefit_styles)
        self.assertIn("@media (prefers-reduced-motion: reduce)", benefit_styles)

    def test_benefit_section_label_matches_dark_app_section(self):
        self.assertIn(
            ".benefits .section-label { color: var(--term-system); }",
            self.styles,
        )
        self.assertIn(
            ".benefits .section-label span "
            "{ color: var(--term-text); border-color: #687889; }",
            self.styles,
        )

    def test_homepage_claims_are_scoped(self):
        self.assertIn("Configure gates", self.benefits)
        self.assertIn("Primary built-in feature workflows", self.benefits)
        self.assertIn("Critical or High", self.benefits)
        self.assertIn("final review", self.benefits)
        self.assertIn("steps, tool traces, changed files, and gate decisions", self.benefits)
        self.assertIn("Claude Code and GitHub Copilot", self.benefits)
        self.assertIn("vary by engine", self.benefits)
        self.assertIn("Single-agent sessions", self.benefits)
        self.assertIn("engines and models per step", self.benefits)

    def test_homepage_omits_unverified_survey_statistics(self):
        self.assertNotIn("Stack Overflow", self.homepage)
        self.assertNotIn("Retool", self.homepage)
        self.assertNotIn("survey", self.homepage.lower())
        self.assertNotIn("%", self.homepage)
