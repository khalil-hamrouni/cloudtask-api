# Data Cleaning Log

## Files

- Source: `tasks_dirty.csv`
- Output: `tasks_cleaned.csv`
- Script: `clean_data.py`

## Before and After

| Metric | Before | After |
|---|---:|---:|
| Rows | 8 | 7 |
| Columns | 5 | 5 |
| Missing values | 2 | 0 |
| Duplicate rows | 1 | 0 |

## Changes

| Task ID | Field | Before | After | Method |
|---|---|---|---|---|
| 2 | Entire duplicate row | Duplicate | Removed | drop_duplicates() |
| 6 | estimated_minutes | NaN | 52.5 | Median |
| 7 | priority | NaN | 3 | Mode |

## Cleaning Decisions

- Removed duplicate rows before calculating replacement values to avoid biased statistics.
- Used the median to replace missing estimated time.
- Used the mode to replace missing priority while preserving valid priority levels.
- Preserved the original CSV files.

## Verification

- Shape: (7, 5)
- Missing values: 0
- Duplicate rows: 0

## Limitations

This is a small synthetic dataset for learning purposes. Imputed values are estimates, not actual observations.