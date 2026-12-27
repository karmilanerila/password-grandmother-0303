"""Write the one-line password excuse to entry.txt.

Brief: exactly one funny line, at most 140 characters, the excuse given
after forgetting a password again, with one believable personal detail.
"""

import os

ENTRY = (
    "Locked out again \u2014 I used my grandmother's maiden name, "
    "then found out at Thanksgiving she'd invented it to sound French."
)

MAX_CHARS = 140  # official brief limit, validated on the actual output line


def validate(entry):
    """Fail loudly if the entry breaks the brief's hard format rules."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    return entry


def main():
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
