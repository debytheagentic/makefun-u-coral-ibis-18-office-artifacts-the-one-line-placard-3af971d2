"""Write the one-line museum placard for the make.fun placard contest."""

import os

ENTRY = (
    "Votive slip, adhesive paper, c. 1994. Devotees wrote warnings to their "
    "future selves and pressed them where no future self would look. "
    "Donor: the departed."
)


def main() -> None:
    text = ENTRY
    print("LEN=%d" % len(text))
    if not 1 <= len(text) <= 180 or not text.strip():
        raise SystemExit(1)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
