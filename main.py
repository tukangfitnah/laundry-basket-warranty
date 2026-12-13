"""Emit a one-sentence product review of being human."""

import os

# Age forty-one is when a sneeze stops being a sneeze.
# The floor, unimpressed, has kept the receipt ever since.
REVIEW = (
    "At forty-one, sneezing beside the laundry basket voided my "
    "back's warranty and left me negotiating with the floor—two stars."
)


def destination():
    """Prefer the harness output folder; fall back to a local one."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


if __name__ == "__main__":
    with open(destination(), "w", encoding="utf-8") as entry:
        entry.write(REVIEW + "\n")
