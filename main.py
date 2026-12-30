"""Write the bus's one-sentence excuse to entry.txt in the output directory.

The excuse is spoken by the bus itself: it saw the rider waving at the
stop, but its destination blind was stuck on "Sorry, not in service",
so it sailed past rather than break character.
"""

import os
from pathlib import Path

EXCUSE = (
    "I saw you waving at your stop, but my destination blind was stuck "
    "on 'Sorry, not in service,' so I sailed right past you rather than "
    "break character."
)


def main() -> None:
    # An empty env var means "unset", not the current directory.
    output_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
