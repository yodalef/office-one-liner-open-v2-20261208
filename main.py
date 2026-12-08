"""Office One-Liner Open entry.

Writes a single office joke to /output/entry.txt.
"""

import os

# The joke: finishing early does not buy peace, it buys worry.
# A deadline met early still leaves the same doubt, only with more time to feed it.
JOKE_TEXT = (
    "I finished the report three days early, which bought me "
    "three full days to worry I had missed something."
)

CHAR_LIMIT = 280


def main():
    line = JOKE_TEXT.strip()
    if not (1 <= len(line) <= CHAR_LIMIT):
        raise ValueError(
            "entry must be 1 to %d characters, got %d" % (CHAR_LIMIT, len(line))
        )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)
    print("wrote %d characters to %s" % (len(line), target))


if __name__ == "__main__":
    main()
