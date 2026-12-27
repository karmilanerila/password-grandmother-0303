"""Write the one-line password excuse to entry.txt."""
import os

ENTRY = "Locked out again \u2014 I used my grandmother's maiden name, then found out at Thanksgiving she'd invented it to sound French."

def main():
    assert len(ENTRY) <= 140 and "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
