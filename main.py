"""The Funniest Sick-Day Excuse — make.fun bounty entry.

Writes a single line, under 200 characters, that someone could send
to call in sick: the funniest excuse that lands in one breath.

Stdlib only. Fully deterministic: the same line is written on every run.
"""

import os

# One line, under 200 characters. Half believable (a plumber's arrival
# window is a real reason to stay home), fresh (no fever, no dog, no
# dead grandmother), and the laugh lands on the last word.
LINE = (
    "The plumber's coming between 8 and noon, which in plumber time "
    "means I'm a hostage in my own apartment until lunch."
)


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
