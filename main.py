"""400-line config excuse (make.fun bounty)."""
import os

LINE = (
    "The config is 400 lines because Hello World now has "
    "feelings, three environments, and a rollback plan — "
    "I just gave it the support system it demanded."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
