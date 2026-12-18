# simulation-regression-toolkit

Tolerance-based comparison of reference and candidate simulation measurements.

Compare two CSV files with columns metric,value. The comparison uses the tolerance
abs_tol + rel_tol * abs(reference). Missing and unexpected measurements fail explicitly.

```sh
python3 tool.py reference.csv candidate.csv --abs-tol 0.001 --rel-tol 0.01
```

The tool emits a JSON report. Any failed measurement produces exit status 1.

## Development

Python 3.9+. Run `python3 -m unittest discover -s tests -v`.

This is a newly developed independent portfolio example using synthetic engineering data.
