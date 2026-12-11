"""A dying laptop spends its final percent on two farewells."""

import os
from pathlib import Path

FAREWELL = (
    "Tell my charger I loved her, "
    "and tell Chrome those 47 tabs finally get to rest in peace."
)


def main() -> None:
    # One breath only: the line must fit the 1-120 character gate.
    assert 1 <= len(FAREWELL) <= 120, len(FAREWELL)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(FAREWELL, encoding="utf-8")


if __name__ == "__main__":
    main()
