import os

SENTENCE = (
    "Whisk a spoon of peanut butter, chili crisp and black vinegar into the "
    "steaming broth, then toss until every springy strand glistens with "
    "nutty, spicy, tangy dan-dan sauce."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    print(SENTENCE)  # echo for local runs


if __name__ == "__main__":
    main()
