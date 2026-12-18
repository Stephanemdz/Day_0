import sys


def to_morse(text: str) -> str:
    """je transforme l'alphabet en morse"""
    morse = {
        " ": "/ ",
        "A": ".- ", "B": "-... ", "C": "-.-. ", "D": "-.. ",
        "E": ". ", "F": "..-. ", "G": "--. ", "H": ".... ",
        "I": ".. ", "J": ".--- ", "K": "-.- ", "L": ".-.. ",
        "M": "-- ", "N": "-. ", "O": "--- ", "P": ".--. ",
        "Q": "--.- ", "R": ".-. ", "S": "... ", "T": "- ",
        "U": "..- ", "V": "...- ", "W": ".-- ", "X": "-..- ",
        "Y": "-.-- ", "Z": "--.. ",
        "0": "----- ", "1": ".---- ", "2": "..--- ", "3": "...-- ",
        "4": "....- ", "5": "..... ", "6": "-.... ", "7": "--... ",
        "8": "---.. ", "9": "----. ",
    }

    text = text.upper()
    # true sinon args bad et tu me return
    assert all(char in morse for char in text), "the arguments are bad"
    resultat = ""
    for char in text:
        resultat += morse[char]
    return resultat.rstrip()
    # rstrip pour supprimer espace qu'il ya a la fin de chaque morse


def main():
    """ici on va verifie l'enté et renvoyer le morse"""
    try:
        assert len(sys.argv) == 2, "the arguments are bad"
        print(to_morse(sys.argv[1]))
    except AssertionError as error:
        print(f"AssertionError: {error}")


if __name__ == "__main__":
    main()

