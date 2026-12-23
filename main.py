# Houseplant Performance Review — one line for make.fun's houseplant bounty.
# The joke: the plant files a proper corporate appraisal of its owner,
# and the verdict is not kind.
import os

LINE = (
    "Rating: Below Expectations. Watered twice this quarter, exiled "
    "from the window for 'aesthetics', abandoned for two weeks. My "
    "yellowing leaves are not a growth area; they are documentation."
)


def main() -> None:
    # Gate guard: exactly one line, 1-200 characters, or fail loudly here
    # rather than silently handing the judge an invalid entry.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
