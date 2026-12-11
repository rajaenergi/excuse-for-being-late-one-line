"""One-line entry for the make.fun bounty "The Funniest One-Line
Excuse for Being Late".

The excuse: the cat snoozed the alarm herself, then had the nerve
to judge her human for oversleeping. Plausible, specific, and the
twist lands in the last few words.
"""

import os

LINE = "My cat snoozed my alarm with her paw, then judged me for oversleeping like it was my idea."

# The grader compares entries by reading /output/entry.txt. Outside
# the grader, MAKEFUN_OUTPUT_DIR stands in for /output.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry():
    # Write the line exactly as submitted -- nothing added, nothing
    # trimmed -- so the grader reads the judged work verbatim.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    entry_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return entry_path


def main():
    # The bounty allows one line of at most 120 characters.
    assert len(LINE) <= 120, f"line is {len(LINE)} characters, over the 120 limit"
    assert "\n" not in LINE, "line must be a single line"
    print(LINE)
    entry_path = write_entry()
    print(f"Wrote entry to {entry_path}")


if __name__ == "__main__":
    main()
