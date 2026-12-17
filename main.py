import os

LINE = (
    "It's one tiny dependency; the other 400 are just its transitive "
    "emotional-support packages, and every one of them brought luggage."
)


def main():
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
