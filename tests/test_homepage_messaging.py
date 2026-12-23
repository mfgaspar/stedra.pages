from pathlib import Path
import re
import unittest


class HomepageMessagingTests(unittest.TestCase):
    def setUp(self):
        root = Path(__file__).resolve().parents[1]
        self.homepage = (root / "index.html").read_text()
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
        self.assertEqual(self.benefits.count('class="benefit"'), 6)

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

    def test_benefits_show_summary_and_explanation_without_interaction(self):
        benefits = self.benefits.split('<li class="benefit">')[1:]
        self.assertEqual(len(benefits), 6)
        self.assertNotIn("aria-hidden", self.benefits)
        self.assertNotIn("<button", self.benefits)

        topics = [
            ("single agent can", "Configure gates"),
            ("feature workflows", "Critical or High"),
            ("run record", "gate decisions"),
            ("reported model", "Claude Code and GitHub Copilot"),
            ("Single-agent sessions", "reusable project"),
            ("single engine", "engines and models per step"),
        ]
        for benefit, topic in zip(benefits, topics):
            detail_text = re.sub(r"<[^>]+>", " ", benefit)
            for phrase in topic:
                self.assertIn(phrase, detail_text)
            self.assertNotRegex(
                detail_text,
                r"(single agent|single harness|one agent|one harness).{0,80}"
                r"(cannot|can't|doesn't|never)",
            )

    def test_benefit_summaries_are_concise(self):
        summaries = re.findall(r'<p class="benefit-summary">(.*?)</p>', self.benefits)

        self.assertEqual(len(summaries), 6)
        for summary in summaries:
            self.assertLessEqual(len(summary), 100)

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
