from pathlib import Path
import unittest


class HomepageMessagingTests(unittest.TestCase):
    def setUp(self):
        self.homepage = (Path(__file__).resolve().parents[1] / "index.html").read_text()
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
        self.assertEqual(self.benefits.count('class="benefit-card"'), 6)

        workflow_headings = [
            "Set the intention",
            "Describe the work",
            "Run with gates",
            "Inspect the result",
        ]
        workflow_positions = [self.homepage.index(heading) for heading in workflow_headings]
        self.assertEqual(workflow_positions, sorted(workflow_positions))
        self.assertLess(self.homepage.index('id="benefits"'), self.homepage.index('id="workflow"'))

    def test_homepage_claims_are_scoped(self):
        self.assertIn("gates you configure", self.benefits)
        self.assertIn("Primary built-in feature workflows", self.benefits)
        self.assertIn("Critical or High", self.benefits)
        self.assertIn("Claude Code and GitHub Copilot", self.benefits)

    def test_homepage_omits_unverified_survey_statistics(self):
        self.assertNotIn("Stack Overflow", self.homepage)
        self.assertNotIn("Retool", self.homepage)
        self.assertNotIn("survey", self.homepage.lower())
        self.assertNotIn("%", self.homepage)
