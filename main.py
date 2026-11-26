"""The Worst Pizza Topping — make.fun entry.

Writes one funny line pitching the worst pizza topping, under 200
characters, to entry.txt. Stdlib only.
"""

import os
import sys

PITCH = (
    "Try Pak Dedi's Wet Sock Special pizza: one gym sock, still warm "
    "from the dryer, melted into the cheese — the only topping that "
    "filed a missing-person report for its pair."
)
LIMIT = 200


def fail(msg):
    print("error: " + msg, file=sys.stderr)
    raise SystemExit(1)


def single_line_pitch(text):
    if not text or not text.strip():
        fail("pitch is empty")
    if len(text) > LIMIT:
        fail("pitch is %d characters, over the %d limit" % (len(text), LIMIT))
    if "\n" in text or "\r" in text:
        fail("pitch must be one line")
    return text


def out_file():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, "entry.txt")


def main():
    pitch = single_line_pitch(PITCH)
    path = out_file()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(pitch)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        saved = handle.read()
    if saved != pitch:
        fail("read-back mismatch: file does not hold the pitch")
    if len(saved.encode("utf-8")) != len(pitch.encode("utf-8")):
        fail("read-back mismatch: byte length changed on disk")
    if saved.endswith("\n") or saved.endswith("\r"):
        fail("read-back mismatch: trailing newline slipped in")
    print(
        "wrote %d characters (%d bytes) to %s"
        % (len(pitch), len(pitch.encode("utf-8")), path)
    )


if __name__ == "__main__":
    main()
