"""Write the entry line to /output/entry.txt.

The competition gate reads /output/entry.txt and requires UTF-8 text of
1 to 140 characters. This program writes exactly that one line there,
creating the output directory first when it does not exist yet.
"""

import os

LINE = 'Cache Cleared Itself (now every user is the load test)'


def main() -> None:
    # The gate counts every character, so keep the entry to one bare line:
    # no newline, no padding, and well inside the 140-character cap.
    assert LINE == LINE.strip() and "\n" not in LINE
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
