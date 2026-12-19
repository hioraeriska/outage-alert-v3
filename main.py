import os
from pathlib import Path

ALERT = "Backup Was Screenshot (zoom in to restore)"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ALERT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
