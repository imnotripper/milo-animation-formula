#!/usr/bin/env python3
"""Milo Animation Formula — writes the scene-locked formula to /output/entry.txt.

Formula: prompt template + workflow + tool chain/settings + scene-by-scene
application for "Milo the Orange Cat and the Rain Lantern". Gate: 1-1000 chars.
"""
import os

FORMULA = """MILO FORMULA — The Rain Lantern
LOCK: Milo = orange tabby, amber eyes, cream belly, red scarf, head:body 1:1.2, 5 dark stripes per flank, cream tail tip. Seed 4177 every shot; S1 keyframe pinned as ref.
SOUND: rain loop -18dB + lantern hum 220Hz sine -24dB + 3-note piano motif; same mix, every scene.
FLOW: 1 storyboard 4 beats 2 keyframes Midjourney --ar 16:9 --style raw 3 Kling 1.6 img2vid 24fps CFG 7 motion 5 4 grade teal-amber LUT, grain 8%.
S1 Rainy street: Milo under awning, neon puddles, wide 35mm.
S2 Finds lantern: close-up 50mm, paw reaches, whiskers catch light, glow spills, hum rises.
S3 Lantern lit: Milo carries it, warm rim light, rain backlit, 85mm.
S4 Glow: street turns gold, final wide 35mm, hum + motif resolve.
GATE: check cat, scarf, hum at every cut; SSIM >= 0.90 vs S1 ref, below -> re-render from S1 ref."""

def main():
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")

if __name__ == "__main__":
    main()
