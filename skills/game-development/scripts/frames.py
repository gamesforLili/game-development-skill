#!/usr/bin/env python3
"""Compare chronological frame intervals from UTF-8 CSV captures. Read-only."""

import argparse
import csv
import json
import math
from pathlib import Path


def positive_fps(raw):
    try:
        value = float(raw)
        if value > 0 and math.isfinite(value) and math.isfinite(1000 / value):
            return value
    except ValueError:
        pass
    raise argparse.ArgumentTypeError("use a finite, positive FPS with a representable frame budget")


def percentile(samples, q):
    """Linear interpolation between adjacent order statistics, including endpoints."""
    n, rem = divmod((len(samples) - 1) * q, 100)
    if not rem:
        return samples[n]
    return samples[n] + (samples[n + 1] - samples[n]) * (rem / 100)


def analyze(path, column, budget):
    samples, invalid_examples = [], []
    invalid = over = run = longest = 0
    worst = 0
    worst_row = start = end = None
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        try:
            header = [s.strip() for s in next(reader, [])]
            if not column or header.count(column) != 1:
                raise ValueError(f"{path}: expected exactly one header named {column!r}")
            index = header.index(column)
            while True:
                row = reader.line_num + 1  # Physical line where this record begins.
                record = next(reader, None)
                if record is None:
                    break
                try:
                    if len(record) != len(header):
                        raise ValueError
                    ms = float(record[index])
                    if not math.isfinite(ms) or ms <= 0:
                        raise ValueError
                except ValueError:
                    invalid += 1
                    if len(invalid_examples) < 5:
                        invalid_examples.append(row)
                    run = 0
                    continue
                samples.append(ms)
                if ms > worst:
                    worst, worst_row = ms, row
                if ms > budget:
                    over += 1
                    if not run:
                        run_start = row
                    run += 1
                    if run > longest:
                        longest, start, end = run, run_start, row
                else:
                    run = 0
        except csv.Error as exc:
            raise ValueError(f"{path}: malformed CSV near line {reader.line_num}: {exc}") from exc
        except UnicodeDecodeError as exc:
            raise ValueError(f"{path}: expected a UTF-8 CSV") from exc
    if not samples:
        raise ValueError(f"{path}: no valid frame intervals ({invalid} invalid records)")
    samples.sort()
    return {
        "file": str(path),
        "valid": len(samples),
        "invalid": invalid,
        "invalid_rows_first_5": invalid_examples,
        **{f"p{q}_ms": percentile(samples, q) for q in (50, 95, 99)},
        "worst_ms": worst,
        "worst_row": worst_row,
        "over_budget": over,
        "over_budget_pct": 100 * over / len(samples),
        "longest_burst_frames": longest,
        "burst_start_row": start,
        "burst_end_row": end,
    }


def show_capture(label, data):
    print(f"{label} {data['file']} | {data['valid']} valid, {data['invalid']} invalid")
    if data["invalid"]:
        print("  Invalid samples break bursts. First invalid rows:",
              ", ".join(map(str, data["invalid_rows_first_5"])))
    print("  " + " | ".join(f"p{q} {data[f'p{q}_ms']:.7g} ms" for q in (50, 95, 99))
          + f" | worst {data['worst_ms']:.7g} ms at row {data['worst_row']}")
    burst = str(data["longest_burst_frames"])
    if data["longest_burst_frames"]:
        burst += f" (rows {data['burst_start_row']}–{data['burst_end_row']})"
    print(f"  Over budget {data['over_budget']}/{data['valid']} "
          f"({data['over_budget_pct']:.3f}%) | longest burst in frames {burst}")


def main():
    parser = argparse.ArgumentParser(
        description="Summarize one interval per frame in chronological UTF-8 CSV order.",
        epilog=("Invalid records break bursts. Row numbers are 1-based physical CSV start lines "
                "including the header. Quantiles interpolate at (N-1) × q. "
                "Differences equal capture minus baseline. No files are modified."),
    )
    parser.add_argument("capture", type=Path, help="candidate CSV with a header")
    parser.add_argument("--column", required=True, help="exact column name for intervals in milliseconds")
    parser.add_argument("--fps", required=True, type=positive_fps, help="target rate, e.g. 60 or 59.94")
    parser.add_argument("--baseline", type=Path, help="optional comparable CSV with the same interval column")
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    args = parser.parse_args()
    budget = 1000 / args.fps
    result = {"column": args.column.strip(), "target_fps": args.fps, "budget_ms": budget}
    try:
        result["capture"] = analyze(args.capture, result["column"], budget)
        if args.baseline is not None:
            result["baseline"] = analyze(args.baseline, result["column"], budget)
            delta = {k: result["capture"][k] - result["baseline"][k]
                     for k in ("p50_ms", "p95_ms", "p99_ms", "worst_ms", "over_budget_pct")}
            delta["over_budget_percentage_points"] = delta.pop("over_budget_pct")
            result["delta"] = delta
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(result, indent=2, allow_nan=False))
        return
    print(f"{result['column']} | target {args.fps:g} FPS | budget {budget:.9g} ms")
    show_capture("Capture", result["capture"])
    if "baseline" in result:
        show_capture("Baseline", result["baseline"])
        print("Capture minus baseline | "
              + " | ".join(f"{key} {delta[key + '_ms']:+.6g} ms" for key in ("p50", "p95", "p99", "worst"))
              + f" | over budget {delta['over_budget_percentage_points']:+.4f} percentage points")


if __name__ == "__main__":
    main()
