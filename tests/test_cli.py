import unittest

from riskmapper.cli import build_report, validate_controls


def valid_control(control_id="RC-001"):
    return {
        "control_id": control_id,
        "clause_ref": "Clause 1.1",
        "category": "investment_scope",
        "rule": "Only approved assets are allowed.",
        "threshold": {"allowed": ["cash"]},
        "severity": "high",
        "system_field": "investment_scope.allowed",
        "evidence": "The clause lists approved assets.",
    }


class CliTests(unittest.TestCase):
    def test_validate_controls_accepts_valid_item(self):
        self.assertEqual(validate_controls([valid_control()]), [])

    def test_validate_controls_rejects_duplicate_ids(self):
        controls = [valid_control("RC-001"), valid_control("RC-001")]

        errors = validate_controls(controls)

        self.assertTrue(any("duplicate control_id" in error for error in errors))

    def test_build_report_contains_control_id(self):
        report = build_report([valid_control()])

        self.assertIn("RC-001", report)
        self.assertIn("Risk-Control Mapping Report", report)


if __name__ == "__main__":
    unittest.main()
