# TSA Claims & Operational Risk Analytics

**Reese (Reezy) Hudson**

Historical TSA claims analysis using Python, pandas, Matplotlib, and GeoPandas. Adapted from an undergraduate data science lab at the University of Tennessee, Knoxville (Spring 2026); the original analytical objectives were provided by the instructor.

## Findings
- 204,267 source rows; 204,266 after exact deduplication.
- 62,977 approved-in-full or settled records: 30.83% of all records and 47.94% of records with known disposition.
- Median nonnegative parsed claim: $115. An unverified $3 trillion outlier remains in the source; the distribution chart displays only values through the 99th percentile.
- LAX leads recorded airport claim volume (9,596). Counts are not passenger-adjusted risk rates.
- 226 airport codes matched unambiguous US coordinates, representing 180,798 claims before map viewport clipping.

![Airport claims](visualizations/07_airports.png)
![Geographic distribution](visualizations/09_map.png)

## Reproduce
Use Python 3.11+ and place the three original files in `data/` as described in [data instructions](data/README.md).

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python analysis.py
```

Alternatively open `notebooks/tsa_claims_analysis.ipynb` in Jupyter. The script generates nine figures and prints summary metrics. See [methodology](docs/methodology.md) and [results](docs/results.json).

## Limitations
Historical records are not representative of current TSA operations. Missing dispositions, anomalous amounts, incomplete dates, and unmatched airport codes limit interpretation. Close amounts are grouped by received year, not payment year. Dataset redistribution and coursework publication permissions must be confirmed before public release.
