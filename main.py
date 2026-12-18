import os

LINE = (
    "I've sat behind you through 412 Zoom calls, and I'd like to know "
    "why you're the one getting paid to sit there quietly."
)


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 200, len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
