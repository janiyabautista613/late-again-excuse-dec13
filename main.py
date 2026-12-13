#!/usr/bin/env python3
"""Late Again: The One-Line Excuse Sprint.

Draft candidates considered:
- "Sorry I'm late, my cat sat on my keys and filed a formal protest when I moved her."
  (cute, but cat-on-keys is a familiar pet excuse)
- "Sorry I'm late — a toddler on the bus held my sleeve hostage until I finished counting to a hundred."
  (vivid, but a little long to blurt in one breath)
- "Sorry I'm late, I had to rescue my shoe from a dog that was wearing it better than me."
  (funny image, but the dog-wearing-it gag needs a beat to land)

Chosen direction: a goat at the door. It is instantly visual, nobody
sees it coming, it is not traffic or an alarm clock, and it sounds
like something blurted out while still catching your breath.
"""

import os
from pathlib import Path

# Polish pass: dropped "front" (dead weight), and gave the goat a
# "9 a.m. meeting" — one concrete, work-flavoured detail that makes
# the standoff funnier and ties the excuse to office hours.
LINE = "Sorry I'm late — I opened my door and a goat was standing there like it had a 9 a.m. meeting with me."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
