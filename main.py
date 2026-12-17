from pathlib import Path

LINE = (
    "At 2:17 a.m., Maya, you whispered into my left corner that your boss "
    "was a vampire; I kept you till 7:05—not kidnapping, witness protection."
)

def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
