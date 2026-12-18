from pathlib import Path

EXCUSE = (
    "I completely forgot, which is impressive, because I remembered it "
    "three times yesterday and felt very organised."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
