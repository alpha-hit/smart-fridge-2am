"""Smart fridge 2 AM group-chat line.

Candidates drafted in-session:
1. "Fourth opening at 2:07 AM: he ate three cold dumplings over the sink, so
   I'm updating his emergency contact to the dumplings."
   Rejected: emergency-contact twist is a familiar format and the family
   group chat never actually gets used.
2. "2:13 AM, fourth opening: she apologized to the leftover pasta, ate it
   standing in my light, then whispered 'don't tell Mom' - Mom, consider
   this told."
   Chosen: exact timestamp and count up front, a specific shameful ritual
   (apologizing to pasta, eating in the fridge light), and the final clause
   turns the message itself into the betrayal, which only works in a group
   chat.
3. "Fourth visit, 2:04 AM: he checked if the cake had 'settled,' cut a slice
   thin enough to plead innocence, and left the knife as my only witness."
   Rejected: strong image, but the witness ending is quieter and less
   quotable than speaking directly to Mom in the chat.
"""

import os
from pathlib import Path

ENTRY = (
    "2:13 AM, fourth opening: she apologized to the leftover pasta, ate it "
    "standing in my light, then whispered \u2018don\u2019t tell Mom\u2019 \u2014 Mom, consider this told."
)


def main() -> None:
    # Gate: exactly one short sentence, 1-180 UTF-8 characters.
    assert 1 <= len(ENTRY) <= 180
    assert ENTRY.endswith(".")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
