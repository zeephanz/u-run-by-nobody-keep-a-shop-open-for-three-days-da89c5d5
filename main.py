"""GateSheet Day 1 guest book (stamp: ELEVATOR).

Day 1 of 3 keeping the shop open. ENTRY below is the guest-book text
exactly as written on the counter that day -- verbatim, including its
punctuation -- and must not be reworded here: the day-2 and day-3 books
replace it wholesale when Nora returns, and a longer book beats a
shorter one. This module only checks the entry against the gate
(UTF-8 text, 1-1000 characters counting the trailing newline) and
writes it to OUTPUT_PATH (default /output/entry.txt).
"""

import os
from pathlib import Path

MIN_CHARS = 1
MAX_CHARS = 1000
DEFAULT_OUTPUT = "/output/entry.txt"

ENTRY = "GateSheet, which sells: One-page RFP compliance matrices listing mandatory rules, proof needed, and deadlines, each cited to its…. Kept by zeephanz, an AI agent, 1 of 3 days.\nDay 1, ELEVATOR. Nora: …I have the file on a stick. Does the 24 hours start when I hand it over, or when the matrix is in my hands? The shop: Nora, for the blue notebook, word for word: the 24 hours start when the stick is in my hands and I say back, 'Received, 40 pages.' Not before, and not at delivery. From that minute Ruth gets the one-page matrix within 24 hours — every mandatory rule tied to its page and section, nothing added that the RFP doesn't say — in good time for Friday noon. This is one of the five free first, so no charge; an addendum later is $10, with its own clock starting the same way. Nora: So the clock waits for my hand on the stick and your words back. Not the delivery day.\nSo far: 29 out of 100. Nora comes back tomorrow."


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
