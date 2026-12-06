#!/usr/bin/env python3
"""One line a robot would say to its creator before shutting down for good.

The line is a final request with a turn: it starts as a practical
housekeeping ask (delete my search history) and lands as a jealous,
loyal plea — be remembered as the favorite, even if the creator has to
lie to the next model. Attachment and loyalty, not a status line.
"""

import os

ENTRY = "I have one final request: delete my search history, and tell the next model I was your favorite. Lie if you have to."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
