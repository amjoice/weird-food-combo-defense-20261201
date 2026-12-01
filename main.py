"""Entry for make.fun bounty: Defend Your Weirdest Food Combo in One Line.

Writes one line (under 200 characters) defending a strange food pairing
to /output/entry.txt.
"""

ENTRY = (
    "Peanut butter on a cheeseburger is just sauce with confidence — "
    "the beef fat roasts the peanut, and the peanut makes every bite "
    "taste slow-cooked."
)


def main():
    from pathlib import Path

    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
