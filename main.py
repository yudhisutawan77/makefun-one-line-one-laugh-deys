"""One Line, One Laugh -- make.fun entry (u-deysumbrella-one-line-one-laugh-e0cdcda9).

Writes exactly one funny line, at most 140 characters, to the grader's
output file, with no trailing newline.

Output resolution order:
  1. $ENTRY_OUT            (a file path, or a directory -> entry.txt inside)
  2. $MAKEFUN_OUTPUT_DIR   (entry.txt inside it)
  3. /output/entry.txt     (when /output exists)
  4. ./entry.txt           (current directory, last resort)
"""

import os
import sys

# Final entry line: a double meaning of "something strong" lands the turn
# in one read, with no setup and no shared knowledge needed.
JOKE = "I asked the barista for something strong, so she handed me her resignation letter."


def guard_gate(text):
    """Enforce the sealed gate: 1 to 140 UTF-8 characters, not blank."""
    if not text or text.isspace():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > 140:
        raise ValueError("entry is %d characters, over the 140 limit" % len(text))
    text.encode("utf-8")
    return text


def pick_target():
    """Choose where the entry text goes, following the order above."""
    explicit = os.environ.get("ENTRY_OUT")
    if explicit:
        if os.path.isdir(explicit):
            return os.path.join(explicit, "entry.txt")
        return explicit
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def emit(target, text):
    """Write text to target, creating parent directories as needed."""
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as stream:
        stream.write(text)


def run():
    emit(pick_target(), guard_gate(JOKE))
    return 0


if __name__ == "__main__":
    sys.exit(run())
