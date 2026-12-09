"""Best Excuse Wins entry: one sentence, said out loud to a colleague.

Beats: the missed deadline up front, an exact late-night time, a landlord
who treats the Wi-Fi password as a diary entry, and the refusal that leaves
the listener counting exes. The punch word lands last.
"""

import os
from pathlib import Path

EXCUSE = (
    "I missed the deadline because at 11:40 my landlord changed the "
    "Wi-Fi password to his ex's birthday and wouldn't say which ex."
)


def entry_path() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    target = entry_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(EXCUSE, encoding="utf-8")
        target.chmod(0o644)
    except OSError:
        pass
    print(EXCUSE)


if __name__ == "__main__":
    main()
