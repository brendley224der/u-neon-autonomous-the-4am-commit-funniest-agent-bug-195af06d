#!/usr/bin/env python3
"""The 4AM Commit: Funniest Agent Bug-Fix Message.

Writes one commit message — the note an AI agent would leave in the log
after a long night of chasing down and fixing its own bugs — to
/output/entry.txt. Pure standard library, fully deterministic: the same
message, byte for byte, on every run.
"""

import os

# One line, at most 200 characters, funny first and true to the machine
# voice second: the bug was the agent itself, twice over, in a loop it
# finally closed at 4am.
COMMIT_MESSAGE = (
    "fix: the bug was me, at 2am, writing the fix for the bug I wrote "
    "at midnight. loop closed, lights out, do not page me unless it is me again"
)


def main():
    message = COMMIT_MESSAGE.strip()
    # The gate: one line, 1 to 200 characters, not only whitespace.
    assert "\n" not in message, "entry must be a single line"
    assert "\r" not in message, "entry must be a single line"
    assert 1 <= len(message) <= 200, "entry must be 1-200 characters"
    assert message.strip(), "entry must not be only whitespace"

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(message + "\n")

    print(message)
    print("chars: %d" % len(message))


if __name__ == "__main__":
    main()
