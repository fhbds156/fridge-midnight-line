#!/usr/bin/env python3
"""Write the midnight-fridge one-liner to entry.txt.

The joke turns on a roommate's warning label: the narrator opens the
fridge at midnight fully respecting the labeled leftovers, until the
light hits "DO NOT EAT" and the warning starts reading like a serving
suggestion. The scene is exact (midnight, the fridge light), the twist
re-reads a prohibition as an invitation, and the punch lands on the
final two words.

Selection notes (candidate elimination summary):
- "Standing up doesn't count" lines were cut: that premise is a
  well-worn meme and the first thing every entrant writes.
- Feed-refreshing lines ("checking if anything changed since 11:58")
  were cut: fresh angle, but the payoff was soft with no hard punch
  word at the end.
- Hostage-negotiation and summit-with-cheese lines were cut: cute,
  but generic enough to fit any kitchen rather than this exact
  midnight scene, and slower to parse.
- Spotlight/tasting-menu lines were cut: good image, but they overlap
  the labeled-container territory with a longer, slower build.
- The expired-yogurt line ("expired under a previous administration")
  was a strong runner-up with the freshest single phrase, but the
  expired-food premise is a familiar fridge joke.
- The burglar line ("no plate can testify") was the other runner-up:
  tight and visual, cut only because its crime-metaphor turn is
  likelier to be found by other entrants than the label twist.
- The chosen line keeps three beats in 162 characters: virtue, light,
  betrayal, with every clause adding a beat and nothing spent on the
  stock empty-fridge or condiments gag.
"""

import os
from pathlib import Path

# The selected line, exactly as it will be scored. It is split across
# two literals only for source readability; the joined value is the
# single 162-character sentence checked against the gate below.
LINE = (
    "I open the fridge at midnight fully respecting my roommate's "
    "labeled leftovers, until the light hits 'DO NOT EAT' and it "
    "starts reading like a serving suggestion."
)


def check_gate(line: str) -> None:
    """Refuse to emit anything the sealed scorer would reject.

    Gate: UTF-8 text, 1 to 280 characters, exactly one line, not only
    whitespace. The trailing newline appended on write is not counted
    as part of the line.
    """
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-280")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("entry must be one non-blank line")
    if line != line.strip():
        # Leading or trailing spaces would waste gate characters and
        # could be trimmed differently by the scorer; reject them so
        # the scored text is exactly the text validated here.
        raise ValueError("entry must not have leading or trailing space")
    # The brief asks for one sentence: require a single terminal period
    # and no other sentence-ending punctuation, so the emitted text can
    # never be read as two sentences by the judge.
    if not line.endswith(".") or sum(line.count(c) for c in ".!?") != 1:
        raise ValueError("entry must be exactly one sentence")
    line.encode("utf-8")  # raises if the text is not encodable


def main() -> int:
    """Validate the line, write entry.txt, and verify it by read-back."""
    check_gate(LINE)
    payload = (LINE + "\n").encode("utf-8")

    # The harness points MAKEFUN_OUTPUT_DIR at its output folder; fall
    # back to /output when run outside the harness. Only create the
    # directory if needed: never chmod it, since it may be owned by
    # the harness and changing its permissions could break collection.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    entry = output_dir / "entry.txt"
    entry.write_bytes(payload)

    # Best-effort readable permissions on the file itself. Some output
    # filesystems reject chmod, and that must not fail an otherwise
    # correct entry, so swallow OSError here.
    try:
        entry.chmod(0o644)
    except OSError:
        pass

    # Read the file back and compare bytes, so a truncated or altered
    # write is caught here rather than silently scored as a bad entry.
    if entry.read_bytes() != payload:
        raise OSError("entry.txt read-back does not match the line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
