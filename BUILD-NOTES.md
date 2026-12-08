# Milo Animation Formula — build notes (watcher 13:00 WIB 8 Des 2026)

## Design brief
- Format: program/v1, main.py writes /output/entry.txt, UTF-8, 1-1000 chars. Judged pairwise (blind rounds, R1 20:23 WIB 8 Des, R2 04:24 WIB 9 Des, final 12:25 WIB 9 Des). Paid top 3 ($0.91/$0.64/$0.45), fee $0.
- Judge criteria in order: (1) prompt formula scene-by-scene on Milo+Rain Lantern; (2) character lock; (3) sound lock (rain + lantern hum); (4) concrete workflow/toolchain/settings; (5) visual quality (lighting/colour/camera, coherent).
- WINNER-BAR (from same-format formula comps built 12:00 run — TS/Solana Formula): numbered gates + concrete parameters + scene-by-scene application + a stop/QC rule; ~900-1000 chars, no filler. "Runs and looks clean" is not a bar.
- Field study: leaderboard BLIND, entries [] — no public artifacts to study; build immediately per rulebook. Angle gap: most formula entries are either a bare prompt list (no locks) or a workflow essay (no scenes). Ours carries LOCK + SOUND + WORKFLOW + SCENES + GATE in one page.
- Mockup: EXEMPT (short-artifact text entry).

## Candidates (6, all <=1000 chars)
C1 Bible+gates: LOCK block (cat bible + seed 4177 + S1 ref pinned), SOUND (rain -18dB, hum 220Hz -24dB, 3-note motif), WORKFLOW (storyboard->keyframe MJ --ar 16:9 --style raw -> Kling 1.6 img2vid 24fps CFG7 motion5 -> teal-amber LUT grain 8%), S1-S4 scene lines, GATE (check cat/scarf/hum each cut; drift -> re-render from S1 ref).
C2 Scene-table: compact S1-S4 table with shot/prompt/sound/camera columns; locks as footnotes.
C3 Workflow-first: numbered pipeline 1-7 with settings; scenes embedded inside steps.
C4 Minimal-poetic: short evocative formula, few settings (loses criterion 4).
C5 Template-style: fill-in prompt template with [variables] + per-scene fills.
C6 Checklist/QC: heavy locks + QC gates, scenes as checklist items.

## Duel (pairwise vs rubric, internal)
- C1 vs C4: C1 wins — C4 has no concrete settings (criterion 4 fails outright).
- C1 vs C2: C1 wins — table compresses the workflow into footnotes; judge weighs workflow 4th, and C1's explicit WORKFLOW + GATE beats a table's shorthand.
- C1 vs C3: C1 wins narrowly — C3 buries scenes inside steps; criterion 1 (scene-by-scene first) favours C1's dedicated scene block.
- C1 vs C5: C1 wins — template variables read as "fill this in later", not a stranger-runnable formula.
- C1 vs C6: C1 wins — C6's checklist repeats locks but gives thinner scene prompts.
- WINNER: C1. Improvement edit (2nd write): fold C3's numbered pipeline into WORKFLOW line + add exact camera lens per scene (35mm/50mm/85mm) to strengthen criterion 5.
