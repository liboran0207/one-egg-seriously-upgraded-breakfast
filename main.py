import os
from pathlib import Path

ENTRY = (
    "Slow-fry the egg in chili crisp until the edges lace, then slide it "
    "over garlicky yogurt on sourdough with herbs, lemon zest and toasted seeds."
)


def validate_entry() -> None:
    assert 1 <= len(ENTRY) < 180
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY


def write_entry() -> Path:
    validate_entry()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    output_file.write_text(ENTRY + "\n", encoding="utf-8")
    return output_file


def main() -> None:
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
