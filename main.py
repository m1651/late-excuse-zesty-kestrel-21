"""Write a one-line late excuse for the make.fun competition."""

from pathlib import Path

EXCUSE = "Sorry I'm late — my alarm clock hit snooze on me, and apparently it gets three."


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
