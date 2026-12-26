# Measure frame pacing from CSV

Use for observed frame intervals. For a planning estimate, divide 1000 by target FPS and label the result as a budget. A budget is independent of evidence that the game meets it.

## Capture

Pick a repeatable scene and input path (E15). Record build, device, refresh and sync modes, resolution, quality tier, dynamic scaling, frame generation and thermal state. Separate cold runs, warm repeats, intentional loading and long sessions (P55, T32). Preserve the chronological intervals. Missing or reordered frames can hide a burst.

Use a UTF-8 comma-delimited CSV with one header and one row per frame. Identify a **duration in milliseconds**, such as a present-to-present interval. Never use an absolute timestamp, FPS, CPU time plus GPU time, or a mix of simulated and generated frames as the interval. Verify units and measurement semantics in the capture tool. For CPU or GPU scope durations alone, label the analysis as scope cost against an interval budget. Those data cannot establish presentation cadence or input latency (E16–E19, R30).

## Run

From the skill folder, pass paths to existing files. The helper is read-only and uses only the Python 3 standard library.

```sh
python3 scripts/frames.py capture.csv --column FrameMs --fps 60
python3 scripts/frames.py after.csv --column "Present interval (ms)" --fps 59.94 --baseline before.csv --json
```

Both captures use the same case-sensitive column name after stripping surrounding whitespace. Durations must be positive finite decimal numbers with a period as the decimal separator. Invalid records, including blank lines and inconsistent field counts, break runs and are excluded from the denominator. The report lists up to five example rows. Ambiguous headers, unreadable files, malformed CSV quoting or zero usable intervals fail with exit code 2. Inspect rejected records before drawing conclusions.

## Interpret and investigate

- p50, p95 and p99 interpolate sorted samples at zero-based index `(N − 1) × q`. Short traces give weak evidence about the tail. Compare repeat runs.
- Over-budget intervals strictly exceed `1000 / fps`. At 50 FPS, 20 ms is on budget. In a sequence of 20, 24, 26, 16, 23 ms, three of five intervals exceed budget and the longest burst lasts two consecutive frames. Check capture precision around the threshold.
- Row numbers identify the first physical line of each record, counting the header as line 1. Ties use the earliest occurrence. Match the burst start and preceding work to a profiler timeline (E17, E18). The worst interval can occur after its cause.
- Deltas are candidate minus baseline. Negative p99 is a shorter tail interval. The over-budget delta uses percentage points. Check input latency, visual parity, timing variation and sustained quality separately (E19, P52, T34). Report contradictory metrics and any capture differences. Avoid assigning a bottleneck from quantiles alone.
