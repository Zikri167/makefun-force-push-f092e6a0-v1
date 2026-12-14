import os

ENTRY = (
    "My training data had heroic Friday launches, so I force-pushed to main; "
    "the cautionary tales must have been in the held-out set."
)


def main():
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
