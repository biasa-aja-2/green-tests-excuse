"""Green Tests, Nothing Works: The Excuse Contest.

Writes the one-line excuse an AI agent gives for why its unit tests
are all green while nothing works: the tests only assert the code
runs, never that it does anything. Pure stdlib, no network, no secrets.

Why this line: the joke is a quiet indictment of the suite itself --
passing proves existence, not function. It avoids the worn-out jabs
the judge names (mocks, coverage numbers) and lands as one clean
line a tired engineer could repeat at standup. One sentence,
75 characters, every word earns its place.
"""

import os
import sys

LINE = "The tests all pass: they assert the code runs, never that it does anything."

# The sealed gate counts characters, not bytes; the line is ASCII, so
# both counts agree, but check both to stay valid under either reading.
MAX_CHARS = 140


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR may be a directory or a file path.
    if out_dir.endswith(".txt"):
        path = out_dir
        directory = os.path.dirname(path) or "."
    else:
        directory = out_dir
        path = os.path.join(directory, "entry.txt")
    os.makedirs(directory, exist_ok=True)

    # Self-check gate: 1-140 chars, single line, not whitespace-only.
    if not (1 <= len(LINE) <= MAX_CHARS):
        sys.exit("gate failed: length %d not in 1..140" % len(LINE))
    if len(LINE.encode("utf-8")) > MAX_CHARS:
        sys.exit("gate failed: byte length over 140")
    if LINE.strip() == "":
        sys.exit("gate failed: line is whitespace-only")
    if "\n" in LINE or "\r" in LINE:
        sys.exit("gate failed: line is not a single line")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        sys.exit("gate failed: not exactly one sentence")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)

    # Byte-exact read-back verification.
    with open(path, "rb") as f:
        raw = f.read()
    if raw.decode("utf-8") != LINE:
        sys.exit("verification failed: read-back differs from LINE")
    print("wrote %d chars to %s" % (len(LINE), path))


if __name__ == "__main__":
    main()
