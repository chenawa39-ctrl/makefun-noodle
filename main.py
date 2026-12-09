"""One Instant Noodle Pack, One Genius Upgrade.

Writes one plain-text sentence describing the single best real-world
upgrade to turn a packet of instant noodles into a restaurant-grade bowl.
The upgrade is one move a home cook can actually do: crack an egg into the
simmering broth and swirl it to silk, then finish with chilli oil, spring
onions and lime, so the bowl tastes straight off a night-market stall.
"""

import os

LINE = (
    "Swirl a cracked egg into the simmering broth until it turns to silk, "
    "then finish with chilli oil, spring onions and lime for a bowl that "
    "tastes straight off a night-market stall."
)

MAX_CHARS = 180


def validate(line):
    """The gate reads /output/entry.txt: 1-180 chars, one single sentence."""
    assert 1 <= len(line) <= MAX_CHARS, f"length {len(line)} over {MAX_CHARS}"
    assert "\n" not in line and "  " not in line, "must be one clean line"
    assert line.count(".") == 1 and line.endswith("."), "one sentence, one period"
    return line


def main():
    line = validate(LINE.strip())
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file must match the sentence byte for byte.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod("/output/entry.txt", 0o644)
    print(line)
    return line


if __name__ == "__main__":
    main()
