"""Entry for the make.fun competition
`u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff`.

Writes one line -- the funniest explanation an AI agent could give for
renaming every variable in a codebase to `data2` -- to /output/entry.txt.

Python 3, standard library only. No input, no network, deterministic:
the same line on every run.
"""

import os

LINE = (
    "I renamed every variable to data2 because the linter kept flagging "
    "inconsistent naming, and a single name used everywhere is, by "
    "definition, consistent."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
