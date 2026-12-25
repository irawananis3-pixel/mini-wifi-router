import os
from pathlib import Path

ENTRY = (
    "I dropped your call for the smart fridge — it asked nicely on 5 GHz, "
    "and unlike you, it never calls me 'the internet box.'"
)


def main() -> None:
    # The router's excuse, exactly as judged: one line, no trailing newline.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
