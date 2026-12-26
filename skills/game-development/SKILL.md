---
name: game-development
description: Use for new or existing video games, from small 2D and web prototypes to large 3D productions. Apply when designing, building, editing, debugging, reviewing, optimizing, testing, shipping or operating a game or its tools and assets, including follow-ups in a game project. Retrieve relevant techniques, workflows, tradeoffs, handoffs and checks for the actual engine, target and task. Skip unrelated coding, general entertainment questions and simply playing a game.
---

# Game development

Use the local fieldbook actively. Even for a small fix, consult the relevant record or recipe before choosing a change. Reuse the relevant guidance already in context when continuing the same task. Keep the work proportional to the request.

## Orient and retrieve

Read the request and nearby project instructions, manifests, scene or code path. Establish what players should experience, what already works, the engine and version, target devices, controls, stage of production and any measured constraint. Preserve the project's workflow. For an empty project choose an appropriate small stack. Ask only when an unresolved choice materially changes the work.

Run the following examples relative to this skill's own directory, using the absolute script path if working in a project. No network or third-party packages are needed for lookup. Search by **one problem or decision at a time** using short English phrases. Translate search terms locally when useful.

```sh
python3 scripts/game.py brief "feet sliding after retarget"
python3 scripts/game.py flow locomotion-and-animation
python3 scripts/game.py show C37 C54 C56 C57 --links
```

- `brief` suggests routes and returns methods, tradeoffs and verification cases. Use `search "term" -n 8` for a shortlist. Check relevant results against project evidence. Keyword matches can be wrong.
- For a process or multi-step change, read the matching `flow SLUG` for owners, sequence, acceptance and recovery. Use `flow C21` to find routes from a record. `--checks` turns a flow or records into a working checklist. Pick only applicable steps.
- For a new game, a milestone or a change that crosses systems, start with [production stages](references/production.md) and connect the needed [workflows](references/workflows.md). For web, 2D, small-team prototypes, tactics, touch or game feel, use [practical recipes](references/gameplay-choices.md).
- For a broad comparison, `guide 1` through `guide 12` connect techniques across disciplines. `studio`, `research`, `chapter` and `guide` without numbers list available topics. `source B001` resolves a citation. For long-tail frames or stutters, see [capture analysis](references/frame-analysis.md).
- If Python is unavailable, use the [reference map](references/reference-map.md) and [workflow index](references/workflows.md). Find the exact entry ID in [fieldbook.json](references/fieldbook.json) or slug in [workflows.json](references/workflows.json). Read the matching record and any linked source needed. Avoid loading entire collections.

## Decide and deliver

1. **Find the actual constraint.** Reproduce the issue or identify the riskiest part of a new feature. Separate simulation, rendering, presentation and content ownership. Establish a baseline with a repeatable scene, input path, save, seed or build.
2. **Choose the smallest solution that meets the goal.** Weigh player impact, feasibility, authoring cost, iteration time, memory, frame time, portability and failure recovery where relevant. Identify what would justify the more sophisticated option. Keep a working fallback for risky changes. Roles can collapse to one person. Small games can use a single test room instead of a studio pipeline.
3. **Do the requested work.** For implementation tasks, change the relevant code or content and run it using the project's normal tools. For advice, explain the choice, downside and turning point for an alternative. Respect existing build and release boundaries. A workflow describes how to proceed and conveys no extra authorization.
4. **Exercise the failure mode.** Use the record's test plus the nearest likely regression. Try actual inputs, transitions, failure and retry. Review visual work in motion at gameplay scale. Compare equivalent captures on target hardware when available. Distinguish observed results, estimates and untested behavior.
5. **Leave usable evidence.** Report the result and relevant verification briefly. For consequential architecture or production choices, adapt the [decision record](references/decision-template.md) to existing project conventions. Avoid creating paperwork for a routine fix.

## Evidence

The research snapshot is dated 2026-12-26. Source records include papers, public abstracts, technical manuals, release notes, standards and studio accounts. Tests, decision rules and workflows are synthesis. Consult current primary sources for new techniques, uncertain facts, version-specific product behavior or shipping requirements. Verify results against the installed engine and actual targets. A published experiment, vendor demo or studio case does not establish suitability for this project. If evidence is missing, make the uncertainty and fallback explicit.
