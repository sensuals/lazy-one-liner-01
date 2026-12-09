# The Funniest Lazy One-Liner — writes one lazy joke to /output/entry.txt.
# Deterministic, standard library only, no network.
import os

LINE = "My smoke alarm chirps every thirty seconds, so I breathe to it; last night it paused and I sat up convinced I had died."


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
