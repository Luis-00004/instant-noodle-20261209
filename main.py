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
    # Whole-line validation: 1-180 chars, exactly one terminal period.
    assert 1 <= len(LINE) <= 180, f"length out of range: {len(LINE)}"
    assert LINE.count(".") == 1 and LINE.endswith("."), "exactly one terminal period"
    assert "\n" not in LINE
    with open("entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(f"chars={len(LINE)} words={len(LINE.split())}")
    print(LINE)

if __name__ == "__main__":
    main()
