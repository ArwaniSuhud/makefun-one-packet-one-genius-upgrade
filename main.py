"""One Packet, One Genius Upgrade — make.fun entry.

Writes a single vivid sentence (1-180 chars) to /output/entry.txt.
The sentence describes one real kitchen upgrade: mounting instant
noodle broth with a cold knob of butter off the heat (monter au beurre),
turning it glossy and silky like a restaurant ramen bowl.
"""

import os
import sys

ENTRY = (
    "Off the heat, whisk a cold knob of butter into the broth until it "
    "turns glossy and silk, coating every noodle so the steam smells "
    "like a ramen bar at midnight."
)

MIN_LEN = 1
MAX_LEN = 180
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("error: entry text is empty or whitespace only", file=sys.stderr)
        return 1
    if len(text) < MIN_LEN or len(text) > MAX_LEN:
        print(
            "error: entry is %d characters, must be %d-%d"
            % (len(text), MIN_LEN, MAX_LEN),
            file=sys.stderr,
        )
        return 1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)

    print("wrote %s (%d characters)" % (OUTPUT_PATH, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
