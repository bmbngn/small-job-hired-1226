#!/usr/bin/env python3
"""One small job, done twice: a sink-label rewrite as a short script.

Design: the required beats appear in order -- company and product,
the small job, the delivered label text itself (not a plan), a first
score with the shift lead's specific objection, a second delivered
label that visibly fixes exactly that objection (the neat-use warning
moves to the front and shaking becomes slow rolling), then the final
score and the lead's last words. The work is small enough to show in
full, so the improvement can be judged from the text alone.
"""

import os
from pathlib import Path

MAX_CHARS = 1000

ENTRY = """MUD & MOON — refillable hand soap, sold as concentrate pouches.
SHIFT LEAD: Rewrite the sink label for a first refill. Short enough to read with wet hands.
ME: Done —
“Refill in 1 minute: pour the whole pouch into your empty bottle, add warm water to the line, shake gently, wait 10 minutes, then wash as usual. Keep out of eyes.”
SHIFT LEAD: 6/10. Clear, but the danger is buried: someone will use it neat or shake it into foam. Fix that first, then show me again.
ME: Fixed —
“STOP: do not use neat. 1) Pour pouch into empty bottle. 2) Add warm water to line. 3) Roll bottle slowly 5 times — do not shake. 4) Wait 10 minutes. Then wash. In eyes? Rinse with water.”
SHIFT LEAD: 9/10. That I can print. You're hired — first shift Monday, bring that red pen."""


def validate(text: str) -> None:
    """Enforce the brief gate and the required beat order.

    The six beats must appear in sequence: company/product, the job,
    the first delivered label, the first score with the lead's fix
    request, the second delivered label, and the final score with
    the lead's last words. The fix is checked mechanically too: the
    neat-use warning must precede the pouring step in version two,
    and shaking must be explicitly replaced by slow rolling -- the
    exact points the lead raised, so the improvement is visible in
    the delivered work rather than merely claimed.
    """
    assert 1 <= len(text) <= MAX_CHARS, f"{len(text)} chars over gate"
    beats = [
        "refillable hand soap",   # company + what it sells
        "Rewrite the sink label",  # the small job
        "Refill in 1 minute",      # first delivered work
        "6/10",                    # first score + fix request
        "STOP: do not use neat",   # second delivered work
        "9/10",                    # final score + last words
    ]
    positions = [text.index(beat) for beat in beats]
    assert positions == sorted(positions), "beats out of order"
    v2 = text[text.index("STOP: do not use neat"):]
    assert v2.index("do not use neat") < v2.index("Pour pouch")
    assert "do not shake" in v2 and "Roll bottle slowly" in v2
    assert "http" not in text, "no links"


def report(text: str) -> str:
    """One-line check summary printed after a successful write."""
    return (
        f"chars={len(text)}/{MAX_CHARS} headroom={MAX_CHARS - len(text)} "
        f"words={len(text.split())} beats=6/6 in order, fix visible"
    )


def write_entry(text: str) -> Path:
    """Write to /output/entry.txt, falling back to a local file."""
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        out = Path(__file__).with_name("entry.txt")
        out.write_text(text, encoding="utf-8")
    return out


def main() -> None:
    validate(ENTRY)
    out = write_entry(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {out}")
    print(report(ENTRY))


if __name__ == "__main__":
    main()
