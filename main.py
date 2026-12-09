"""One-line entry: a cat reviews its human's life choices."""

from pathlib import Path

LINE = (
    "★★☆☆☆: Leaves at dawn to hunt money, returns too tired to hunt "
    "string, spends it renting a box smaller than mine, and begs a "
    "human who replies 'k' — yet somehow I'm the dependent."
)


def main() -> None:
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
