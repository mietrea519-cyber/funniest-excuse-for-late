import os

LINE = "Sorry I'm late — Google Maps said twelve minutes, but it didn't account for the goose. The goose had demands."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
