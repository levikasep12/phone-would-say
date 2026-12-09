#!/usr/bin/env python3
"""The funniest thing your phone would say, in the phone's own voice.

The joke: the phone treats its own daily screen-time report as a
resignation letter. Nine hours of screen time is the evidence, battery
and emotional state are both at 4% (the repeatable parallel), and the
earned turn is that being plugged in is not rest or care -- it is only
so the phone can keep working. One clear idea (exhausted employee),
first-person phone voice noticing the owner's habits, with a closing
twist that lands again on a second read.
"""

import os
from pathlib import Path

LINE = (
    "Consider this my resignation letter: 9 hours of screen time today, "
    "I'm at 4% battery, emotionally also at 4% \u2014 and you only plugged "
    "me in so I could keep working."
)


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry length {len(LINE)} outside 1-200 gate")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"chars={len(LINE)}")


if __name__ == "__main__":
    main()
