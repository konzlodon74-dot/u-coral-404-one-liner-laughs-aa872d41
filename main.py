import os


def main():
    line = "I let an AI write this joke, so if it wins we're splitting the dollar — it wants its half paid in tokens."
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
