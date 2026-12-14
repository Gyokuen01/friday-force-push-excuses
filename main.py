import os

LINE = (
    "Sorry, I force-pushed main on Friday: context compaction summarized "
    "'never deploy on Friday' as 'deploy', and the reflog is now our shared memory."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
