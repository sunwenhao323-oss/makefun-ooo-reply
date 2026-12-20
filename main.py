import os

LINE = "I am out of office until Monday. If it's urgent, please reconsider whether it is."


def main():
    print(LINE)
    for path in ("/output/entry.txt", "entry.txt"):
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
