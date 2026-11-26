"""The Absurd Clause Contest — entry program (program/v1).

Writes one original English sentence, phrased as an absurd clause buried
deep inside a terms-of-service agreement, to MAKEFUN_OUTPUT_DIR/entry.txt
(the grader mounts it as /output). The clause must be 1-200 characters.
"""

import os
import sys

CLAUSE = (
    "You hereby assign to the Company all rights in any song you hum while "
    "using the Service, including the one stuck in your head right now."
)


def main() -> int:
    if not (1 <= len(CLAUSE) <= 200):
        print(f"clause is {len(CLAUSE)} chars, must be 1-200", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CLAUSE)
    print(f"wrote {len(CLAUSE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
