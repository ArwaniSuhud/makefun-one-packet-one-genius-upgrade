"""Entry writer for the 'One Packet, One Genius Upgrade' challenge.

The program emits one sentence about a single instant-noodle upgrade:
take the broth off the heat and mount it with a cold knob of butter
(monter au beurre) so it turns glossy and silky, like a ramen bar
at midnight. Output goes to /output/entry.txt, one line, UTF-8.
"""

import os
import sys

SENTENCE = (
    "Off the heat, whisk a cold knob of butter into the broth until it "
    "turns glossy and silky, coating every noodle so the steam smells "
    "like a ramen bar at midnight."
)

LOWER_BOUND = 1
UPPER_BOUND = 180
DEST_DIR = "/output"
DEST_FILE = os.path.join(DEST_DIR, "entry.txt")
FILE_MODE = 0o644


def validate_text(candidate):
    """Check the entry against the harness rules; return an error or None."""
    cleaned = candidate.strip()
    if not cleaned:
        return "entry must contain at least one visible character"
    size = len(cleaned)
    if size < LOWER_BOUND or size > UPPER_BOUND:
        return (
            "entry is %d characters long; the harness accepts %d-%d"
            % (size, LOWER_BOUND, UPPER_BOUND)
        )
    if "\n" in cleaned or "\r" in cleaned:
        return "entry must fit on a single line"
    return None


def write_entry(text):
    """Create the output folder if needed and write the entry as UTF-8."""
    os.makedirs(DEST_DIR, exist_ok=True)
    with open(DEST_FILE, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(DEST_FILE, FILE_MODE)
    return DEST_FILE


def run():
    problem = validate_text(SENTENCE)
    if problem is not None:
        print("cannot write entry: " + problem, file=sys.stderr)
        return 1
    path = write_entry(SENTENCE.strip())
    print("entry saved to %s (%d characters)" % (path, len(SENTENCE.strip())))
    return 0


if __name__ == "__main__":
    sys.exit(run())
