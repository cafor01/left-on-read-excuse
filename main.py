"""Write the selected one-sentence excuse to the make.fun output path."""

from pathlib import Path


OUTPUT_PATH = Path("/output/entry.txt")
SENTENCE = (
    "I replied in my head while the kettle boiled, then opened our chat to see how "
    "long you'd been ignoring me."
)


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
