# Gameplay choices for small teams, web and 2D

Find a symptom below. The numbers are worked examples for tuning. Use the fieldbook IDs for related decisions, evidence and tests.

**Contents** · First playable · Browser timing · Arcade steering · Jump feel · Sweeps and platforms · Turn tactics · Camera · HUD and touch · Hit feedback · Content scale · Generation · Accessibility · Performance

## First playable and restart · P4 G2 G3 G49 G57

Build one loop in the existing stack. Give the player something to recognize, a consequential action, a visible result and a way to try again. A precision game needs the real controller and collision even with placeholder art. A tactics prototype can test decisions on a static board before animating moves. If mood or readability is the uncertainty, make one representative scene with final-scale silhouettes and lighting.

Watch an unfamiliar player start, act, fail and retry. Record the first misunderstood state. Fix missing feedback before adding instructions. Restart repeatedly and check that timers, listeners and spawners return to one active instance each. Clear action queues, jump grace timers and pending events on retry. If jump is held at restart, require release before another rising edge can count. Ignore key-repeat events for single presses.

## Browser timing, hitching and held keys · E9 E10 E15 E95 G7

Use elapsed time for cosmetic motion. For collisions or reproducible play, keep one simulation clock. Reuse an existing fixed physics loop where available. Otherwise accumulate frame time, advance in fixed steps, then interpolate previous and current poses with the remaining fraction. Queue input edges for the appropriate tick, consume each once and keep held states separate.

A local game can drop excessive catch-up time after a stall. A synchronized game needs its session's recovery policy. On focus loss clear held inputs, cancel unresolved gestures and reset the local timing baseline on resume. Replay a tap shorter than a render frame at 30, 60 and 120 Hz, then hide the tab during a jump. Check for duplicate actions and a resume teleport.

## Arcade steering and drift · G8 G9 E19

Choose immediate target velocity for precise dodges. For momentum, move velocity toward the target by at most acceleration times step duration. Clamp diagonal input length to one while preserving analog magnitudes. Rescale radial stick magnitude above dead zone d (0 ≤ d < 1) with (m − d) / (1 − d), clamped to [0,1]. Handle a centered stick without dividing by zero.

Tune braking from desired stopping distance. At 240 pixels/s and 24 pixels of travel, constant deceleration starts at 240² / (2 × 24) = 1,200 pixels/s². Test actual stopping distance, a full reversal, slow analog motion and keyboard diagonals before adding visual lean.

## Platformer jump height and late input · G7 G9 G27 E43

For an upward-positive axis, target height H and time to apex T imply initial speed 2H/T and downward gravity magnitude 2H/T². For H = 72 pixels and T = 0.30 s, start at 480 pixels/s and 1,600 pixels/s². Measure the actual apex after discrete integration. A separate descent gravity changes landing time and range.

If presses just before landing vanish, buffer the jump request. If a player steps off an edge just before pressing, briefly retain ground eligibility. Consume both allowances on a successful jump and restore eligibility only on genuine landing. At 60 ticks/s a six-tick window is 100 ms. Test inside and outside each window, a low ceiling and holding jump across landing.

## Thin walls, one-way and moving platforms · E34 E37 E38 E43

Use simple shapes and tile queries for axis-aligned worlds. A fast projectile moving 20 pixels per tick can cross a four-pixel wall between overlap tests. Sweep its shape, process the earliest blocking contact and handle initial penetration separately. For one-way platforms test that the previous feet were above the previous surface and that relative motion crosses downward. Apply support motion once, including launch inheritance if desired. Ride a lift up and down, jump through its underside, drop through, then land across a tile seam.

## Turn tactics, previews and undo · G4 G5 E14 E15 E52

Represent a turn as validated commands that produce state changes and an ordered event list. Animate those events independently. Use the same rule evaluator for previews, AI and commit. Preview on copied state with an isolated random stream. For small boards store a pre-turn snapshot including generator state. Move to command logs and periodic snapshots if history grows costly.

Use breadth-first search for equal-cost reachable cells and bounded Dijkstra for varying nonnegative costs. For one goal, use A* with a lower-bound heuristic. Compare previews against executed costs, skip all animations and undo then replay a turn. Board state and subsequent random outcomes should agree.

## Action camera and pixel jitter · G11 G12 G14 E9

Start with a fixed room or a dead zone. Add velocity-based look-ahead if hazards enter view too late. For frame-independent smoothing toward a stationary target, blend by 1 − exp(−ln(2) × elapsed / half-life). Snap on cuts and respawns. In pixel art, retain fractional simulation positions and round the final relative screen position on the intended pixel grid. Test slow scrolling, rapid reversals, map boundaries and landing with shake disabled.

## HUD, touch and input routing · G44 G45 G46 G47 E94

For a web game, consider native controls for menus and the canvas for world-space cues. Give the top modal first refusal of actions and restore prior focus when it closes. Bind each touch to its initiating control until release or cancellation. For an axis-aligned canvas, subtract the displayed play rectangle's origin, scale by logical size divided by displayed play size, then invert the camera transform for world picking. Exclude letterbox bars. Verify corners, resizing, simultaneous move and fire, remapping and closing a menu without firing.

## Hit feedback and overlapping effects · G17 G18 G42 W39 A36 A37

Distinguish wind-up, contact and recovery. Produce damage from the simulation, then derive flash, sound, recoil and optional vibration from the confirmed event. For a single-hit swing, suppress repeated contacts by attack instance and target. For repeated damage include the allowed tick or pulse. Add hit pause only if it preserves input and timing expectations. Strike two targets through a hitch. Count damage events and verify that effects never obscure the next actionable cue.

## Content scaling and upgrades · G36 G37 G41 P6 T11

Hand-author unique rules. Move repeated variants into typed records with stable IDs, units, defaults and bounds once changes become repetitive. Validate references and costs before loading a level. Estimate progression with a few concrete runs. At 20 guaranteed coins per clear, an 80-coin unlock takes four clears from zero without spending. Replay after buying optional supplies and after repeated failure. Check that critical purchases remain reachable.

## Procedural levels and softlocks · G31 G43 E14 P51

Prefer authored layouts when sequencing matters. For replayability, preserve a designed progression spine and vary rooms, encounters or rewards around it. Split random streams for layout, loot and cosmetics. Validate states such as cell plus key inventory, including consumed resources and one-way transitions. A reachable exit from spawn can coexist with a later softlock. Verify required states have an exit or deliberate recovery. Bound regeneration attempts and retain a tested fallback. Save failed seeds with generator version and replay them before expanding the seed sweep.

## Accessibility and readable challenge · G23 G51 G52 G53 G54 G56

Identify the skill the game tests. Keep that decision meaningful while offering alternate gestures, hold toggles, independent timing adjustments or pause-to-plan where compatible. Reinforce hue with shape or pattern, sound direction with visible cues, and rapid motion with stable indicators. Complete onboarding, a demanding encounter and retry with muted sound, reduced effects, larger text and remapped controls. Treat these checks as preparation for evaluation with affected players.

## Web and mobile frame cost · E16 E17 R12 T32 W36

Measure a representative busy scene before changing architecture. Doubling both backing dimensions quadruples pixel count. Temporarily reduce world resolution while preserving HUD scale. If timing improves, inspect translucent coverage and full-screen passes. If it barely changes, inspect simulation, draw submission, layout and allocation spikes. Compare steady play with cold startup and a warmed device. At 60 Hz the interval is about 16.67 ms. Report slow frames and responsiveness alongside average rate.
