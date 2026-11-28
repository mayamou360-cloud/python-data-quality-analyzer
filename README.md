# Python Data Quality Analyzer

A lightweight, zero-dependency Python toolkit for automated dataset profiling, missing-value detection, duplicate row identification, and structured data quality reporting.

## Features
- **Missing Value Analysis:** Calculates exact counts and percentages of null or blank values per column.
- **Duplicate Detection:** Identifies exact duplicate records across tabular datasets.
- **Column Profiling:** Summarizes non-null counts, unique cardinality, and top frequent values.
- **CSV & In-Memory Support:** Works directly with Python dictionaries or CSV files via `DataQualityAnalyzer.from_csv()`.

## Project Structure
- `analyzer.py` — Core `DataQualityAnalyzer` class and CLI demo.
- `test_analyzer.py` — Unit test suite built with Python's `unittest` framework.

## Usage
```python
from analyzer import DataQualityAnalyzer

records = [
    {"id": "1", "name": "Alice", "score": "92"},
    {"id": "2", "name": "", "score": "85"},
    {"id": "1", "name": "Alice", "score": "92"},
]

analyzer = DataQualityAnalyzer(records)
print(analyzer.generate_report())
