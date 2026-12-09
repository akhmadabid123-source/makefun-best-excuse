"""Best Excuse Wins one-liner (make.fun program/v1 entry)."""

import os

LINE = (
    "My landlord changed the Wi-Fi password at 11:40 at night "
    "to his ex's birthday and refused to say which ex."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE)
        os.chmod(out_path, 0o644)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
