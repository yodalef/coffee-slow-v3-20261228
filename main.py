"""Write the coffee machine's one-line Monday excuse to entry.txt."""

import os
from pathlib import Path

LINE = (
    "I'm not slow, I'm rationing: one bean is left rattling in my hopper, "
    "and it refuses to be Monday's first casualty."
)


def main() -> None:
    assert len(LINE) <= 160, f"line is {len(LINE)} characters, over the 160 limit"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
