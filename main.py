"""The Microwave's Best Excuse: one line, in the appliance's own voice.

The excuse lands squarely on the brief — heating stopped, spinning
continues — with the turntable/DJ twist doing the comic work.
"""

import os
from pathlib import Path

ENTRY = "I quit heating and became a DJ — your leftovers are just spinning on my turntable."


def main():
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
