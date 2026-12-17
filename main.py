"""One Line: The Funniest Excuse for Being Late to Work (make.fun entry).

Writes one excuse line (102 chars) to /output/entry.txt.

Method (copywriter + eval-frameworks skills): 25 hand-written candidates,
head-to-head gate sliced by the judge's criteria in order (funny excuse,
setup/punchline payoff, originality over cliche, tight and sayable aloud,
relatable and boss-safe), then a 5-pass edit with passes kept separate.

thinking_revised: the tightest candidate was a snooze-button line ending
in "hidden fees", but sliced scoring put originality above tightness and
snooze is the premise most of the field submits. The car software-update
premise keeps modern-tech relatability with a fresher twist, and the
specific "20 minutes" keeps the absurdity believable enough to tell a boss.
"""

import os
from pathlib import Path

ENTRY = (
    "I left early; my car picked today to update its software "
    "and needed 20 minutes to remember it's a car."
)


def write_entry() -> Path:
    candidates = [
        Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")),
        Path("output"),
    ]
    last_error = None
    for directory in candidates:
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_text(ENTRY, encoding="utf-8")
            return target
        except OSError as error:  # /output not writable locally
            last_error = error
    raise last_error


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {len(ENTRY)} characters to {written}")
