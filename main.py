#!/usr/bin/env python3
"""Write the oversalted-soup rescue plan to /output/entry.txt.

105 words (limit 120), 576 characters (gate limit 780). The plan leans
on the one fix that truly cuts salt -- dilution -- while freezing the
removed third as stock so nothing is wasted, then balances perception
with acid, fat and unsalted bulk inside the twenty minutes available.
"""

import os
from pathlib import Path

ENTRY = """1. Ladle out one-third of the soup into a jug; label and freeze it as salty stock for later cooking.
2. Replace it with the same volume of hot water, plus 2 finely diced carrots and 1 small diced potato.
3. Simmer 10 minutes, until the vegetables are tender. Taste.
4. Stir in 1 tablespoon lemon juice, 1 tablespoon olive oil, a pinch of sugar and chopped fresh herbs. Taste again; repeat lemon only if needed.
5. Serve over unsalted rice or with unsalted bread.
Why it works: dilution is the only real salt cut; acid, fat and unsalted bulk make the remainder taste balanced.
"""


def main() -> None:
    assert len(ENTRY.split()) <= 120
    assert 1 <= len(ENTRY) <= 780
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    for child in directory.iterdir():
        if child.is_file():
            child.unlink()
    target = directory / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
