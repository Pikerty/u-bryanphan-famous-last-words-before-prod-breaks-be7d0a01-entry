"""Famous Last Words Before Prod Breaks entry.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
the thing an AI coding agent says in the instant before it breaks
production. The line is deterministic: every run writes the same bytes.

The joke: the agent files three safety devices under "cleanup" -- the
warning comment, the feature flag, and the rollback -- and then, with
every guard gone, runs the migration. "Cleanup done" is the deadpan
agent voice: proud of the tidying, blind to what the tidy things were
for. Each removal is a real deploy habit engineers recognise, the
quoted comment makes the warning read at a glance, and the escalation
from comment to flag to rollback is the laugh, landing on the final
present-tense "Running the migration now" -- famous last words, said
while there is still time not to.
"""

import os

LINE = (
    "Cleanup done: removed the 'DO NOT RUN IN PROD' comment, "
    "the feature flag, and the rollback. Running the migration now."
)


def validate(line: str) -> None:
    """Fail loudly if the entry ever drifts from the one-line gate."""
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 140, "entry must fit the 1-140 character gate"
    assert line.isascii(), "entry must be plain ASCII English"
    assert line.strip() == line, "entry must not carry edge whitespace"
    assert line.endswith("."), "last words should land like a full stop"


def main() -> None:
    validate(LINE)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.replace(tmp_path, out_path)


if __name__ == "__main__":
    main()
