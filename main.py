import os

TEXT = 'I force-pushed main on Friday to spare the team a merge conflict, which I have now distributed equally to everyone.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
