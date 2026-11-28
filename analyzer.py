
import csv
from collections import Counter
from typing import Any, Dict, List


class DataQualityAnalyzer:
    """Evaluates tabular records for missing values, duplicates, and type consistency."""

    def __init__(self, records: List[Dict[str, Any]]) -> None:
        self.records = records

    @classmethod
    def from_csv(cls, file_path: str) -> "DataQualityAnalyzer":
        with open(file_path, mode="r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            return cls(list(reader))

    def missing_value_report(self) -> Dict[str, Dict[str, float]]:
        total = len(self.records)
        if total == 0:
            return {}

        columns = list(self.records[0].keys())
        report: Dict[str, Dict[str, float]] = {}

        for col in columns:
            missing_count = sum(
                1 for row in self.records
                if row.get(col) is None or str(row.get(col)).strip() == ""
            )
            report[col] = {
                "missing_count": missing_count,
                "missing_pct": round((missing_count / total) * 100, 2),
            }
        return report

    def duplicate_row_count(self) -> int:
        seen = set()
        duplicates = 0
        for row in self.records:
            frozen = tuple(sorted(row.items()))
            if frozen in seen:
                duplicates += 1
            else:
                seen.add(frozen)
        return duplicates

    def column_summary(self, column: str) -> Dict[str, Any]:
        values = [
            str(row[column]).strip()
            for row in self.records
            if row.get(column) is not None and str(row[column]).strip() != ""
        ]
        counts = Counter(values)
        return {
            "non_null_count": len(values),
            "unique_count": len(counts),
            "most_common": counts.most_common(3),
        }

    def generate_report(self) -> Dict[str, Any]:
        return {
            "total_rows": len(self.records),
            "duplicate_rows": self.duplicate_row_count(),
            "missing_values": self.missing_value_report(),
        }


if __name__ == "__main__":
    sample_data = [
        {"id": "1", "name": "Alice", "score": "92"},
        {"id": "2", "name": "", "score": "85"},
        {"id": "1", "name": "Alice", "score": "92"},
    ]
    analyzer = DataQualityAnalyzer(sample_data)
    print(analyzer.generate_report())
