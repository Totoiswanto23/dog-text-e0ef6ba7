"""Write the funniest text a dog would send its human.

The bounty wants one line of at most 160 characters, in a believable
dog voice, written to ``entry.txt`` in the output directory.
"""

import os
from pathlib import Path

MAX_CHARS = 160

# The joke: a dog treating a skipped goodbye as a hostage negotiation,
# with one sock as leverage and cheese as the ransom.
ENTRY = (
    "URGENT: you left without saying goodbye to ME specifically. "
    "I have eaten one (1) sock in protest. Negotiations are open. Bring cheese."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY == ENTRY.strip(), "entry must not pad its one line with spaces"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
