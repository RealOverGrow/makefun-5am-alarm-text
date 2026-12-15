# Authored by Denireng for make.fun, 2026-12-15.
"""Write the 5 a.m. alarm-clock text to $OUTPUT_DIR/entry.txt (default /output)."""
import os

LINE = (
    "5:00, Marcus; for 312 mornings you called me cruel, so I forwarded "
    "your 11:47 p.m. 'new me tomorrow' to your 6 a.m. gym buddy."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip() and LINE.endswith(".")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
