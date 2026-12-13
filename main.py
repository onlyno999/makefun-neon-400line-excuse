"""The excuse for a 400-line Hello World config."""

OPENING = "The config is 400 lines because Hello World now has feelings,"
NEEDS = "three environments, and a rollback plan"
CLOSING = "I just gave it the support system it demanded."


def build_excuse():
    # The dash is where the engineer stops apologising.
    return " ".join([OPENING, NEEDS, "—", CLOSING])


def main():
    import os

    excuse = build_excuse()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(excuse + "\n")
    print(excuse)


if __name__ == "__main__":
    main()
