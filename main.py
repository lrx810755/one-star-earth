"""make.fun entry: One-Star Reviews of Planet Earth.

Writes the one-line 1-star review of Planet Earth to entry.txt.
"""

import os
from pathlib import Path

# One line giving a 1-star review of Planet Earth.
# One line, 130 characters, within the 1-159 character limit.
# Entry is 130 chars of a 159-char limit; entry.txt has no trailing newline.
# Verified 2026-12-02: run exits 0, entry.txt byte-exact, no trailing newline.
LINE = "One star: stunning views, but the landlord never fixes the weather, the rent is paid in Mondays, and the neighbours keep drilling."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
