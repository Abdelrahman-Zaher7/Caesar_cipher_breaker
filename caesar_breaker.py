def encrypt(message, key):
    cryptedTEXT = ""
    for character in message:
        if character.isascii() and character.isalpha():
            shift = ord('A') if character.isupper() else ord('a')
            new_char = chr((ord(character) - shift + key) % 26 + shift)
            cryptedTEXT += new_char
        else:
            cryptedTEXT += character

    return cryptedTEXT


def brute_force(ciphertext):
    risultati = []

    for chiave in range(26):
        testo = encrypt(ciphertext, -chiave)
        risultati.append((chiave, testo))

    return risultati

def main():
    print("=== ATTACCO BRUTE FORCE AL CIFRARIO DI CESARE ===\n")

    ciphertext = input("Inserisci il testo cifrato: ")

    print("\nProvando tutte le chiavi possibili\n")

    risultati = brute_force(ciphertext)

    for chiave, testo in risultati:
        print(f"Chiave {chiave:2d}: {testo}")


if __name__ == "__main__":
    main()