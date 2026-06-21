import unittest

import build


class BuildDiagnosticReportTests(unittest.TestCase):
    def test_failed_module_is_explicitly_failed_in_metadata(self):
        report = build.build_diagnostic_report(
            [
                ("healthy-module", True, 0.25, "ok", "artifact.bin"),
                ("ghost-module", False, 0.5, "simulated failure", None),
            ],
            "deadbeef",
        )

        self.assertEqual(report["overall_status"], "failed")
        self.assertEqual(report["failed_modules"], ["ghost-module"])
        self.assertEqual(report["passed_modules"], ["healthy-module"])
        self.assertEqual(report["failed"], 1)
        self.assertEqual(report["passed"], 1)

        modules = {module["name"]: module for module in report["modules"]}
        self.assertEqual(modules["ghost-module"]["status"], "failed")
        self.assertFalse(modules["ghost-module"]["success"])
        self.assertIn("simulated failure", modules["ghost-module"]["output"])
        self.assertEqual(modules["healthy-module"]["status"], "passed")
        self.assertTrue(modules["healthy-module"]["success"])

    def test_summary_names_failed_modules(self):
        results = [
            ("one", True, 0.1, "", None),
            ("two", False, 0.2, "boom", None),
            ("three", False, 0.3, "bang", None),
        ]
        self.assertEqual(build.failed_module_names(results), ["two", "three"])


if __name__ == "__main__":
    unittest.main()
