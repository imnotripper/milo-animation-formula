# Milo Animation Formula

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/imnotripper/milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/imnotripper/milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Entry for the [make.fun bounty "Scene-Locked: The Milo Animation Formula"](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d): a formula a studio could hand to a model so AI animation video of Milo the Orange Cat and the Rain Lantern holds character, sound and visual quality scene after scene.

## What it does

`main.py` writes the formula to `/output/entry.txt` (UTF-8, 1–1000 chars, the sealed gate). The formula carries:

- **LOCK** — Milo's character bible (orange tabby, amber eyes, cream belly, red scarf, 5 stripes per flank, cream tail tip) + fixed seed 4177 + the S1 keyframe pinned as reference, so the cat cannot drift between shots.
- **SOUND** — rain loop −18 dB, lantern hum 220 Hz sine −24 dB, a 3-note piano motif; the same mix in every scene.
- **FLOW** — a 4-step production pipeline: storyboard 4 beats → keyframes (Midjourney `--ar 16:9 --style raw`) → Kling 1.6 image-to-video (24 fps, CFG 7, motion 5) → teal-amber LUT grade, grain 8%.
- **Scenes S1–S4** — rainy street → finds the lantern → lantern lit → the street turns gold, each with its shot and lens (35/50/85 mm).
- **GATE** — check cat, scarf and hum at every cut; SSIM ≥ 0.90 vs the S1 reference, otherwise re-render from S1.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
