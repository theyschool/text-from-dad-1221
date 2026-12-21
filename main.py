import os

LINE = (
    "No. I already said no in the garage yesterday, "
    "this text is just the paperwork. Also, who touched the thermostat? - Dad"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
