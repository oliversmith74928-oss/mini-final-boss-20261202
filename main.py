"""Name the Final Boss — entry program.

Writes a single final-boss name (1-60 characters) to
``<MAKEFUN_OUTPUT_DIR>/entry.txt``. Deterministic: the same name is
written on every run. Only the Python standard library is used, and
the program writes only into the output directory given by the
MAKEFUN_OUTPUT_DIR environment variable (falling back to /output).
"""

import os

BOSS_NAME = "The Last Threnody"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(BOSS_NAME + "\n")


if __name__ == "__main__":
    main()
