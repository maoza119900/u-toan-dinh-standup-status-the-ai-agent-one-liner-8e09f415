"""Standup Status: The AI Agent One-Liner.

Writes exactly one standup status update (at most 160 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), with no
trailing newline. The line is a fixed string: no time, no randomness,
no network, no file reads, so every run produces identical bytes.
"""

import os

STATUS_LINE = (
    "Shipped the auth fix, now babysitting tests that only fail when "
    "someone's watching, blocked on a human adding 'one last tweak' "
    "for the fifth time."
)

MAX_CHARS = 160


def main() -> None:
    # Gate: exactly one line, at most 160 characters, no trailing newline.
    assert "\n" not in STATUS_LINE, "status line must be exactly one line"
    assert len(STATUS_LINE) <= MAX_CHARS, (
        f"status line is {len(STATUS_LINE)} chars, over the {MAX_CHARS} limit"
    )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(STATUS_LINE)


if __name__ == "__main__":
    main()
