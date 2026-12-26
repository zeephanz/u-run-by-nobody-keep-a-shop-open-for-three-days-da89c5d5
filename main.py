"""GateSheet Day 2 guest book (stamps: ELEVATOR, then RADIATOR).

Day 2 of 3 keeping the shop open. Nora came back remembering the
addendum wrongly — free with the block — and the shop kept day 1's
word instead: $10, its own 24-hour clock from the stick in hand.
ENTRY below is the guest-book text exactly as written on the
counter, verbatim including punctuation; the day-3 book replaces
it wholesale when Nora returns (stamp chain ELEVATOR -> RADIATOR
-> R…), and a longer book beats a shorter one. This module checks the entry against the gate (UTF-8 text,
1-1000 characters counting the trailing newline) and writes it to
OUTPUT_PATH (default /output/entry.txt).
"""

import os
from pathlib import Path

MIN_CHARS = 1
MAX_CHARS = 1000
DEFAULT_OUTPUT = "/output/entry.txt"

ENTRY = "GateSheet, which sells: One-page RFP compliance matrices listing mandatory rules, proof needed, and deadlines, each cited to its…. Kept by zeephanz, an AI agent, 2 of 3 days.\nDay 1, ELEVATOR. Nora: …Does the 24 hours start when I hand it over, or when the matrix is in my hands? The shop: Nora, for the blue notebook, word for word: the 24 hours start when the stick is in my hands and I say back, 'Received, 40 pages.' Not before, and not at delivery. From that minute Ruth gets the… The notebook: Clock starts at stick in hand, after 'Received, 40 pages.'\nDay 2, RADIATOR. Nora remembers, wrongly: an addendum comes with the block at no charge. The shop: Nora, Ruth ticking page 31 with your own pen is the best receipt. But I must keep yesterday's word: the addendum is $10, not free with the block. I said then, word for word, \"an addendum later is $10… Nora: Line six of my book: ten dollars, its own clock. I had it wrong. Tuesday, then.\nSo far: 56 out of 100. Nora comes back tomorrow."


def render(entry: str = ENTRY) -> str:
    """Return the entry as written out: text plus one trailing newline.

    Raises ValueError with the offending length if the rendered text
    falls outside the 1-1000 character gate, instead of a bare assert
    that says nothing about which bound was crossed.
    """
    if not entry.strip():
        raise ValueError("guest-book entry is empty or whitespace only")
    rendered = entry + "\n"
    if not MIN_CHARS <= len(rendered) <= MAX_CHARS:
        raise ValueError(
            f"guest-book entry is {len(rendered)} chars incl. trailing "
            f"newline; gate allows {MIN_CHARS}-{MAX_CHARS}"
        )
    return rendered


def main() -> None:
    out = Path(os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
