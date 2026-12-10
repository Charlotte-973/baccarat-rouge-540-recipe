#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes a short DIY recipe recreating the Baccarat Rouge 540 scent at
home from its public notes to /output/entry.txt.

Stdlib only, deterministic, no network, no reads outside this repo.

Draft history (v1 -> critique -> v2 revision):
  v1: Full recipe with materials, drop counts, blend order, dilution,
      maceration and wear/storage notes.
      Critique: (a) the drop total (~99 drops = ~5 ml) contradicted
      the text's claim of "10 ml concentrate"; (b) saffron was listed
      as "infusion" with no steeping step, so a first-time blender
      could not make it; (c) oakmoss had no safety note although it
      is a known sensitiser; (d) at 1,081 characters it FAILED the
      1-1000 character gate.
  v2: Fixed the arithmetic (concentrate stated as ~5 ml, dilution
      takes 2.5 ml of it), added the overnight saffron steep, added
      the low-atranol oakmoss + patch-test safety notes, and trimmed
      wording to 977 characters, inside the gate with margin.
"""

import os
import stat

RECIPE = (
    "DIY Baccarat Rouge 540 -- an original inspired-by blend, not the "
    "commercial formula.\n"
    "\n"
    "MATERIALS (from Perfumer's Apprentice or Eden Botanicals): saffron "
    "threads, jasmine absolute, amberwood accord, ambroxan (safe "
    "stand-in for ambergris, never real ambergris), fir balsam, "
    "cedarwood oil, sugar-cane absolute, low-atranol oakmoss absolute, "
    "perfumer's alcohol, amber glass bottle.\n"
    "\n"
    "BLEND (concentrate, ~5 ml), base to top: amberwood 30 drops, "
    "ambroxan 20, fir balsam 15, cedarwood 12, oakmoss 4; then jasmine "
    "8; then saffron infusion 10 (threads steeped in alcohol "
    "overnight). Swirl and rest 24 hours.\n"
    "\n"
    "DILUTE -- 2.5 ml concentrate + 7.5 ml perfumer's alcohol = 25% "
    "eau de parfum.\n"
    "\n"
    "MACERATE -- 4-6 weeks, cool and dark in the amber bottle; shake "
    "weekly. Ready when the alcohol edge is gone and it smells round, "
    "sweet and woody.\n"
    "\n"
    "WEAR & STORE -- patch-test on your inner arm; if skin reddens, "
    "dilute further. 2-3 sprays on pulse points. Keep cool, dark, "
    "upright; use within a year."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # World-readable outputs: the grader reads /output as another user.
    os.umask(0o022)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.chmod(OUTPUT_DIR, 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP
              | stat.S_IROTH)


if __name__ == "__main__":
    main()
