# SPDX-License-Identifier: MIT
"""Write the expired-session notice to /output/entry.txt."""

from pathlib import Path

ENTRY_TEXT = "Your session expired. Log in again: your grant application filed itself incomplete, receipt stamped in your name."


def main() -> None:
    # ponytail: fixed single-line output; no config or generation needed.
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters, one line.
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")
    assert 1 <= len(ENTRY_TEXT) <= 199


if __name__ == "__main__":
    main()
