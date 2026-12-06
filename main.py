"""Friday-ship-lie entry: one fixed line, written to /output/entry.txt
and echoed to stdout, byte for byte, with no trailing newline.
Uses only the standard library, with no network calls and no randomness."""

import sys

ENTRY = "fix: replaced the password check with a compliment, login success up 100%, shipping Friday 4:59pm."


def emit(line):
    """Persist the line to the output file, then mirror it to stdout."""
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    sys.stdout.write(line)
    sys.stdout.flush()


if __name__ == "__main__":
    emit(ENTRY)
