import unittest

from budget_advisor import create_budget_advice


class BudgetAdvisorTests(unittest.TestCase):
    def test_requires_take_home_income(self):
        advice = create_budget_advice(0, {}, {}, 1, 30)
        self.assertIn("Enter your monthly take-home income", advice)

    def test_flags_limits_over_income_and_spending_over_budget(self):
        advice = create_budget_advice(
            1000,
            {"Housing": 600, "Entertainment": 500, "Savings": 0},
            {"Housing": 650},
            10,
            30,
        )
        self.assertIn("limits exceed income", advice)
        self.assertIn("Housing: over limit", advice)

    def test_gives_actionable_pace_guidance(self):
        advice = create_budget_advice(
            2000,
            {"Food": 500, "Savings": 400},
            {"Food": 350},
            10,
            30,
            "KES",
        )
        self.assertIn("spending is ahead of the month", advice)
        self.assertIn("Unallocated income", advice)
        self.assertIn("KES", advice)


if __name__ == "__main__":
    unittest.main()
