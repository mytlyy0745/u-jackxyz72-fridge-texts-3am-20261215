"""The Fridge Texts at 3AM — a judged-artifact entry for make.fun.

One short line: the text message a fridge would send its owner at 3am.
The voice is dry, slightly needy, and oddly observant about the kitchen
after midnight — four door-openings, nothing taken, a cheesecake stared
down, and a fridge quietly hoping it was the point all along.

Writes the line to /output/entry.txt (UTF-8), falling back to ./entry.txt
if /output is not writable. Standard library only.
"""

import os

LINE = (
    "hey. opened me 4 times since 2am. taken nothing. just stared at "
    "the cheesecake in my light. it hasn't blinked. checked twice. "
    "if you wanted me, just say so."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
        path = "/output/entry.txt"
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
        path = "./entry.txt"
    print(LINE)
    print(f"{len(LINE)} characters (limit 160) -> {path}")


if __name__ == "__main__":
    main()
