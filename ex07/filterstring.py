import sys


def filter_words(text: str, size: int) -> list:
    """Retourne les mots dont la longueur est superieure a size."""
    words = text.split(" ")
    return [word for word in words if (lambda w: len(w) > size)(word)]


def main():
    """Verifie les deux arguments et affiche la liste filtree."""
    try:
        assert len(sys.argv) == 3, "the arguments are bad"
        text = sys.argv[1]
        size = int(sys.argv[2])
        assert all(c.isalnum() or c == " " for c in text), (
            "the arguments are bad"
        )
        print(filter_words(text, size))
    except (AssertionError, ValueError):
        print("AssertionError: the arguments are bad")


if __name__ == "__main__":
    main()

