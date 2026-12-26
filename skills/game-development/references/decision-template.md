# Project decision record

Duplicate this page for each consequential choice. Keep projected costs separate from measured results.

## Context

- Date, owner, reviewers and next review trigger
- Player problem and reproduction steps
- Engine, branch, revision, target platforms, device and driver
- Entry IDs, source editions, experimental status and licensing constraints
- Hard limits for time, memory, storage, network and authoring effort
- Simpler baseline, alternatives and reasons any are excluded

## Test plan

- Representative scenes, content revision, settings, replay inputs, seeds and camera paths
- Primary quality measure, acceptable error and release-blocking failure cases
- Cold and warm runs, worst content combination, interruption and recovery
- Affected departments and handoff artifacts
- Accessibility, fallback behavior, older save or content compatibility

| Measure | Baseline | Candidate | Limit | Evidence |
| --- | --- | --- | --- | --- |
| Player outcome or visual error | | | | |
| CPU and GPU critical path | | | | |
| Median, p95 and p99 frame interval | | | | |
| Input or response latency | | | | |
| Peak memory, bandwidth and package size | | | | |
| Authoring, build, review and correction time | | | | |
| Test coverage and regressions | | | | |

## Disposition

- Adopt, trial, defer or reject and why
- Remaining uncertainty, exception owner and deadline
- Default settings, alternate tiers and fallback path
- Build IDs, captures, dashboards, source revisions and linked tasks
- Failure trigger, rollback action, compatibility impact and recovery test
