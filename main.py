#!/usr/bin/env python3
"""Write the One Formula, Same Face entry.txt (stdlib only)."""
import os
from pathlib import Path

# Part 1: title + verbatim anchor (face + style + light lock).
PART_1 = (
    "ONE FORMULA, SAME FACE\n"
    "ANCHOR (verbatim, never edit): Mira Vale, 28, heart-shaped face, "
    "thick straight brows, amber eyes, crescent scar left cheek, "
    "freckles across nose, black bob, silver streak right, gold hoop "
    "left ear, rust-red blazer; flat gouache illustration, ink outlines, "
    "teal/ochre/rust/cream palette, paper grain; 6:40 a.m. light from "
    "camera-left, warm 3200K rim, shadows falling right.\n"
)

# Part 2: fill-in template + the same character in three scenes + checklist.
PART_2 = (
    "TEMPLATE: [ANCHOR] + [SCENE] + [ACTION] + [PROP] + [MOOD]; face 3/4 "
    "to camera, same seed/reference; never change hairstyle, age, outfit, "
    "palette or light direction.\n"
    "SCENES: 1) [ANCHOR] Mira at a rainy tram stop, shaking a wet umbrella, "
    "wry. 2) [ANCHOR] Mira in a rooftop greenhouse, pruning tomato vines, "
    "calm. 3) [ANCHOR] Mira at a night-market stall, tasting noodles, steam "
    "past her scar, delighted.\n"
    "CHECK: scar left, streak right? brows/amber eyes same? only 4 palette "
    "colours? light left, shadows right? gouache grain, no photo drift? "
    "Any no = regenerate; never reword the anchor."
)

ENTRY = PART_1 + PART_2


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of range"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(ENTRY, encoding="utf-8")
    # Round-trip check: what landed on disk must match exactly.
    assert out_file.read_text(encoding="utf-8") == ENTRY
    print(f"wrote {out_file} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
