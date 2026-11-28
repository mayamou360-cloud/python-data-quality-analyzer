import unittest
from analyzer import DataQualityAnalyzer


class TestDataQualityAnalyzer(unittest.TestCase):
    def setUp(self) -> None:
        self.sample = [
            {"id": "1", "city": "Cairo", "age": "24"},
            {"id": "2", "city": "", "age": "30"},
            {"id": "1", "city": "Cairo", "age": "24"},
        ]
        self.analyzer = DataQualityAnalyzer(self.sample)

    def test_missing_value_report(self) -> None:
        report = self.analyzer.missing_value_report()
        self.assertEqual(report["city"]["missing_count"], 1)
        self.assertAlmostEqual(report["city"]["missing_pct"], 33.33)
        self.assertEqual(report["id"]["missing_count"], 0)

    def test_duplicate_row_count(self) -> None:
        self.assertEqual(self.analyzer.duplicate_row_count(), 1)

    def test_column_summary(self) -> None:
        summary = self.analyzer.column_summary("city")
        self.assertEqual(summary["non_null_count"], 2)
        self.assertEqual(summary["unique_count"], 1)

    def test_empty_dataset(self) -> None:
        empty_analyzer = DataQualityAnalyzer([])
        self.assertEqual(empty_analyzer.missing_value_report(), {})
        self.assertEqual(empty_analyzer.duplicate_row_count(), 0)


if __name__ == "__main__":
    unittest.main()
