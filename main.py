#!/usr/bin/env python3
"""Write the Monday-morning commit message entry to /output/entry.txt.

One sentence, in the voice of a git commit message, explaining why
production broke on Monday morning. Deterministic: same bytes every run.

Gate: the sealed scorer wants /output/entry.txt as UTF-8 text of 1 to
200 characters, not only white space; this line is 132 characters.
"""
import os

LINE = (
    "fix(prod): Monday 6am outage - Friday's 'temporary' hotfix expired, "
    "took the cache with it, and paged the only engineer still asleep"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
