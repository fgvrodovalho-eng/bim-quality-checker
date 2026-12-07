# BIM Quality Checker

Audit a CSV export before a model coordination review. The checker flags missing required values, repeated element IDs and asset tags assigned to different elements. It does not infer geometric clashes from tabular data.

```sh
python checker.py example.csv > findings.json
```

The synthetic fixture produces three findings: a missing level and duplicate ID on line 3, and a tag reused on line 4. Each JSON record contains the rule, source line and affected field. Duplicate findings reference the original line. Exit codes are 0 (clean), 1 (findings) and 2 (invalid input). Use Python 3.8+.

**CSV contract.** Use a comma-delimited UTF-8 file with `element_id,category,level,asset_tag`. Each row represents one tagged element from one model snapshot. IDs are compared as strings and tags are compared case-insensitively. A repeated identifier flags a duplicate record for review.

**Sheet schedules.** The original Portuguese CLI remains available for semicolon-separated sheet tables with the header `numero;titulo;revisao`. Run `python auditar.py sheets.csv` to identify missing values and duplicate sheet numbers.
