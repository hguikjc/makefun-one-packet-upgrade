import os

SENTENCE = (
    "Whisk peanut butter, chili crisp and black vinegar into the hot broth, "
    "then toss the noodles until every springy strand is glossy with nutty, "
    "spicy, tangy dan-dan-style sauce."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    print(SENTENCE)


if __name__ == "__main__":
    main()
