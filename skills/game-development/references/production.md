# Operating a game project

Use the rows that fit the assignment. A one-day prototype may combine the first four into one playable test. For a live game, start at the failing behavior and trace backward to its owner. In a large team, specify who receives each artifact, its version and a concrete acceptance test. Keep status in the project's existing system.

## From idea to retirement

| Phase | Question and useful routes | Evidence before expanding | Recovery if it fails |
| --- | --- | --- | --- |
| Concept | Which player decision will the game reward? Use `pitch-to-greenlight` and `first-playable`. | A playable action, visible outcome and retry that a fresh player can explain. A funding case also needs a staffing and cash scenario. | Remove surrounding content and test the core interaction again. |
| Feasibility | What could make the idea infeasible? Use `choose-renderer`, `controller-and-camera`, `simulation-replay`, `network-simulation` or `visual-direction` depending on risk. | A measured high-risk interaction in the intended environment with a simpler fallback. | Preserve the player goal while changing a technical assumption, scale or device tier. |
| Vertical slice | Can a team repeat this quality? Pair `layout-and-generation`, `mesh-to-game`, `rig-and-contact`, `sound-effects-pipeline` and `change-to-build` as applicable. | A cooked representative area, a difficult transition, budget captures and actual production time including corrections. | Build a second instance with the same tools. Fix the handoff that depended on heroics. |
| Planning and staffing | How much can the team finish? Use `scope-to-milestone`, `hire-to-contribution`, `external-production` and `tool-adoption-and-recovery`. | An inventory by cost class, capacity by discipline, cross-team dependencies, contingency and named cut list. | Cut low-value combinations before weakening a defining interaction. Replan dependencies of every cut. |
| Production | Can independently made work meet in the game? Use `dcc-to-runtime`, `editor-operation`, `repeatable-build-test` and the feature's own route. | A clean build reproduces current assets and a changed source updates all dependents. Critical gameplay paths are playable early. | Bisect at boundaries using a known-good source, importer, runtime asset or build. |
| Feature and content completion | Can every required path start, progress, save, restore and finish? Use `runtime-state-ownership`, `ui-and-accessibility`, `suspend-save-settlement`, `localization-turnover` and `risk-based-qa`. | A scenario matrix covers failure, alternate order, missing devices, different inputs, languages and previously shipped saves. | Rank by player impact, frequency and recoverability. Give each exception an owner, reproduction and retest. |
| Performance and polish | Which problem limits the actual experience? Use `hitch-and-thermal-triage`, `temporal-image`, `post-color` and `mix-and-delivery`. | A comparable worst-case replay at each quality tier including cold starts, warm repeats and long play. | Measure a feature disabled. Revert changes that harm responsiveness or remove an essential cue. |
| Release | Can this exact build install, run, update and recover? Combine `ratings-and-certification`, `store-and-campaign` and `release-and-patch`. | A versioned candidate, tested package graph, requirements evidence, symbols, patch chain and fallback plan. | Distinguish client, content, configuration and server remedies. Check save compatibility before choosing rollback. |
| Live operation | Are players safe to continue and can the team recover? Use `service-readiness`, `support-and-moderation`, `incident-to-hotfix` and `season-and-experiment`. | An observable rollout, bounded failure conditions, customer impact assessment, recovery rehearsal and verified end-of-event state. | Contain the affected feature, preserve evidence and validate repair before resuming the rollout. |
| Retirement | What remains accessible and reproducible? Use `sunset-and-preserve`. | A rights-aware archive, data disposition plan, dependency inventory and tested restore. | Identify the first missing dependency. Distinguish a preserved build from a playable service. |

## Three cross-team traces

**Attack through a wall.** Check the target at input time, then the authoritative contact test, animation window, server result and presentation event. Draw the camera ray, weapon path and contact volume on the same timeline. Compare behavior with effects disabled. A duplicated particle does not establish two damage events. Use G17, G18, E37, E79, C52, W38 and A36.

**A door with a moving handle.** Design owns whether the door opens, animation owns the grip, physics owns obstruction, navigation owns traversability, rendering owns light leakage and sound owns portal state. Use one transition ID to check a canceled interaction, destroyed handle, save during movement and reentry after streaming. Use G6, C21, C22, E54, L6, A27 and E97.

**A translated scene starts late.** Follow the stable line ID through edit revision, localized take, facial solve, subtitle segment, bank packaging, prefetch and playback clock. Compare a cold start with a warm replay. Check skip, missing audio and repeated triggers before changing the edit length. Use A9, A14, C41, G54, P67, A39 and C81.

## Scale a task to the team

- **One mechanic.** Use its record, one representative edge case and an in-game check. Reuse the current engine and project conventions.
- **A feature crossing teams.** Record the state owner, consumer, update timing, payload units, identity, interruption path and the evidence expected at handoff.
- **A whole production.** Build a coverage table from the workflow index. Mark each route applicable, deferred or out of scope with a reason. Assign dependencies, a responsible person, an acceptance test and a fallback. Resolve the highest-risk unknowns before scaling content.
- **A new method.** Use guide 12. Reproduce the baseline and compare at matched quality or cost. Include integration, authoring, build, storage and maintenance costs. Restrict conclusions to the tested configuration.
