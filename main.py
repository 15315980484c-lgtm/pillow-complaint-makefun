"""Your Pillow's Funniest One-Line Complaint About You — make.fun entry."""

import os

ENTRY = (
    "You've drooled on me 412 nights, punched me into a croissant at 3:07, "
    "then flipped me like the cool side hadn't met you yet."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
