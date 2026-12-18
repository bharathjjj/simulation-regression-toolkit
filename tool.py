import argparse
import csv
import json
import math

def read_metrics(path):
    metrics = {}
    with open(path, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            name = row["metric"].strip()
            value = float(row["value"])
            if not name or name in metrics or not math.isfinite(value):
                raise ValueError("Invalid or duplicate measurement")
            metrics[name] = value
    if not metrics:
        raise ValueError("No measurements")
    return metrics

def compare(reference, candidate, absolute, relative):
    if any(not math.isfinite(t) or t < 0 for t in (absolute, relative)):
        raise ValueError("Tolerances must be finite and nonnegative")
    report = []
    for metric in sorted(reference.keys() | candidate.keys()):
        if metric not in candidate:
            report.append({"metric": metric, "status": "missing"})
        elif metric not in reference:
            report.append({"metric": metric, "status": "unexpected"})
        else:
            expected, actual = reference[metric], candidate[metric]
            if not math.isfinite(expected) or not math.isfinite(actual):
                raise ValueError("Nonfinite measurement")
            delta = abs(expected - actual)
            limit = absolute + relative * abs(expected)
            if not math.isfinite(delta) or not math.isfinite(limit):
                raise ValueError("Measurement or tolerance overflow")
            report.append({"metric": metric, "status": "pass" if delta <= limit else "fail",
                           "reference": expected, "candidate": actual, "error": delta, "limit": limit})
    return report

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("reference")
    parser.add_argument("candidate")
    parser.add_argument("--abs-tol", type=float, default=0.0)
    parser.add_argument("--rel-tol", type=float, default=0.01)
    args = parser.parse_args()
    report = compare(read_metrics(args.reference), read_metrics(args.candidate), args.abs_tol, args.rel_tol)
    print(json.dumps(report, indent=2, allow_nan=False))
    return int(any(item["status"] != "pass" for item in report))

if __name__ == "__main__":
    raise SystemExit(main())
