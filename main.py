import os

LINE = "Sorry — my badge expired overnight, so I watched the 9 AM call through the glass door like a visitor."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
