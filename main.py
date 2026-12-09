#!/usr/bin/env python3
"""Write one text to /output/entry.txt.

Entry for the make.fun bounty "How to Make Madam Moiselle Perfume"
($2 (8 paid places, 1st $0.64), https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374),
by @piratedyan-02.

The text is fixed and deterministic: the program writes the same bytes
on every run. Judge brief: one short DIY 'inspired by' recipe from the public notes (top orange, mandarin, bergamot, orange blossom; heart Turkish rose, jasmine, ylang ylang, mimosa; base patchouli, white musk, vanilla, vetiver, tonka, opoponax); judged first on fidelity to the scent profile, then whether the steps could be followed, then safety and clarity.
"""

import os
from pathlib import Path

LINE = (
    "18% oils in perfumer's alcohol: bergamot 4, mandarin 3, orange blossom 3, rose 3, jasmine 2, ylang 2, patchouli 2, vanilla 1, vetiver 1, tonka 1; macerate 4 weeks in the dark, filter, rest 2 days. Patch-test skin first; never ingest."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
