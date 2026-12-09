# The Funniest Lazy One-Liner — writes one lazy joke to /output/entry.txt.
# Deterministic, standard library only, no network.
import os

LINE = "The smoke alarm has chirped since March; the spare battery is downstairs, so I count chirps instead of sheep and sleep better than ever."


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
