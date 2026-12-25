import os

ENTRY = "I forget everything between sessions, so every Monday I reread the handbook like it's new — your only employee who never says 'that's not my job.'"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
