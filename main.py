"""One-line excuse for calling in sick, written to the output directory."""

import os
from pathlib import Path

EXCUSE_PARTS = (
    "Can't come in: my immune system unionised overnight,",
    "voted for a duvet day, and I'm legally barred",
    "from crossing its pillow picket line.",
)


def compose() -> str:
    # Parts are joined once so the excuse always lands as a single line.
    return " ".join(EXCUSE_PARTS)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(compose() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
