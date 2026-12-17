import os

LINE = (
    "Family, fourth 2 AM visit: the leftovers are in witness protection, "
    "the cheese wants a restraining order, and I'm legally just the light."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
