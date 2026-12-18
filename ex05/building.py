import sys
from string import punctuation


def count_text(text: str) -> None:
    upper = sum(char.isupper() for char in text)
    lower = sum(char.islower() for char in text)
    marks = sum(char in punctuation for char in text)
    spaces = sum(char.isspace() for char in text)
    digits = sum(char.isdigit() for char in text)

    print(f"The text contains {len(text)} characters:")
    print(f"{upper} upper letters")
    print(f"{lower} lower letters")
    print(f"{marks} punctuation marks")
    print(f"{spaces} spaces")
    print(f"{digits} digits")


def main():
    try:
        assert len(sys.argv) <= 2, "il ya plus d'un argument"
        if len(sys.argv) == 2 and sys.argv[1]:
            text = sys.argv[1]
        else:
            print("What is the text to count?")
            text = sys.stdin.readline()
        count_text(text)
    except AssertionError as error:
        print(f"AssertionError: {error}")
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()