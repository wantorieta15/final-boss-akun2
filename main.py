"""Entry for 'Name the Final Boss' (make.fun), account 2.

Writes a single original final-boss name -- three words, nothing else --
to entry.txt. The name was chosen for weight when spoken aloud, for
memorability, and for hinting at a ruler whose very name is forbidden:
a king whose name must never be said, which is itself the menace.
"""

import os
import sys


# The name is built from its spoken parts so the entry stays one value
# assembled in exactly one place.
NAME_PARTS = ("The", "Unspoken", "King")


class FinalBossEntry:
    """One original final-boss name and the write that emits it."""

    def __init__(self, parts):
        self.parts = tuple(parts)

    @property
    def name(self):
        return " ".join(self.parts)

    def emit(self, out_dir):
        """Write the name to entry.txt, directly, world-readable."""
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(self.name)
        os.chmod(path, 0o644)
        return path


def build_name():
    """Join the name parts into the single boss name."""
    return FinalBossEntry(NAME_PARTS).name


def resolve_output_dir():
    """Return the directory the grader expects entry.txt in."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(name, out_dir):
    """Write the name to entry.txt, directly, world-readable."""
    return FinalBossEntry(name.split()).emit(out_dir)


def main():
    write_entry(build_name(), resolve_output_dir())
    return 0


if __name__ == "__main__":
    sys.exit(main())
