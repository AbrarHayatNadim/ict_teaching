# match ... case chooses one block by value (Python 3.10 or newer)
letter = input("Enter a small letter: ")
match letter:
    case "a" | "e" | "i" | "o" | "u":
        print(letter, "is a vowel")
    case _:
        print(letter, "is a consonant")
