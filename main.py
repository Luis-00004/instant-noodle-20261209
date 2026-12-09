#!/usr/bin/env python3
"""Build Luis's entry for 'One Instant Noodle Pack, One Genius Upgrade'
(make.fun slug u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993).
Stdlib-only, deterministic: writes entry.txt (one plain-text sentence, <=180 chars).
Angle (Mode 12): ice-water shock for noodle chew — a real ramen-shop technique.
Distinct from Mola (deep-fry half-cooked noodles in shallot oil) and Kiko
(plating/theater: soft egg placed beside the bowl, not on top).
"""
# Parts of the one-sentence upgrade (joined with single spaces).
# SETUP: the ice-water shock.
SETUP = "Shock the cooked noodles in ice water for ten seconds,"
# ACTION: the return to the broth and what the chill does.
ACTION = "then plunge them back into the simmering broth \u2014 the chill tightens every strand"
# PAYOFF: the restaurant-chewy result.
PAYOFF = "into springy, restaurant-chewy noodles."

LINE = " ".join([SETUP, ACTION, PAYOFF])

def main():
    # Per-part validation BEFORE writing: each part must be non-empty,
    # plain single-line text with no leading/trailing whitespace.
    parts = [SETUP, ACTION, PAYOFF]
    for part in parts:
        assert part, "empty part"
        assert "\n" not in part and "\r" not in part, "part must be plain single-line text"
        assert part == part.strip(), "part must not have leading/trailing whitespace"
    # Em-dash validation: the line's single "—" (U+2014) joins the action
    # to the payoff; no ASCII hyphen-minus may stand in as a dash.
    assert LINE.count("\u2014") == 1, "line must contain exactly one em-dash"
    assert " - " not in LINE, "ASCII hyphen-minus must not be used as a dash"
    # Whole-line validation: 1-180 chars, exactly one terminal period.
    assert 1 <= len(LINE) <= 180, f"length out of range: {len(LINE)}"
    assert LINE.count(".") == 1 and LINE.endswith("."), "exactly one terminal period"
    assert "\n" not in LINE
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Self-check: re-read what was written and prove it is exactly LINE.
    with open("/output/entry.txt", encoding="utf-8", newline="\n") as f:
        written = f.read()
    assert written == LINE + "\n", "/output/entry.txt content differs from LINE"
    print(f"chars={len(LINE)} words={len(LINE.split())}")
    print(LINE)

if __name__ == "__main__":
    main()
