import os

ENTRY = (
    "Butter the outside, mayo the inside, layer sharp cheddar with "
    "gochujang honey and pickled jalapeños; griddle low and slow, "
    "rest 60 seconds, then pull for the stretch."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
