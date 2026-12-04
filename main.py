LOWER_ALPHABETS = "abcdefghijklmnopqrstuvwxyz"
UPPER_ALPHABETS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def main():
    print("Program starting.\n")
    rows = collectingWords()
    cipher = ciphering(rows)
    
    # Ask the user what they want to do
    choice = input("Do you want to show or save the ciphered text? (show/save): ").strip().lower()
    
    if choice == "show":
        print("\n#### Ciphered text ####")
        print(cipher.strip())
        print("\n#### Ciphered text ####")
    elif choice == "save":
        savingCipheredText(cipher)
    else:
        print("Invalid choice.")
        
    print("Program ending.")

def collectingWords():
    print("Collecting plain text rows for ciphering.")
    row = input("Insert row(empty stops): ")
    rows = ""
    while row != "":
        rows += row + "\n"
        row = input("Insert row(empty stops): ")
    
    return rows    


def ciphering(rows):
    cipher = ""
    for row in rows.split("\n"):
        if row != "":
            cipherRow = ""
            for character in row:
                if character in LOWER_ALPHABETS:
                    newCharacter = shiftCharacter(character, LOWER_ALPHABETS)
                elif character in UPPER_ALPHABETS:
                    newCharacter = shiftCharacter(character, UPPER_ALPHABETS)
                else:
                    newCharacter = character
                cipherRow += newCharacter
            cipher += cipherRow + "\n"    
    return cipher

def savingCipheredText(cipher):
    filename = input("Insert filename to save: ")
    if filename == "\n" or filename == "":
        print("File name not defined.")
        print("Aborting save operation.")
    else:
        writeFile(filename, cipher)
        print("Ciphered text saved!")

# --- Helper functions required by the test suite ---

def shiftCharacter(character, alphabet):
    position = 0
    for i in range(len(alphabet)):
        if alphabet[i] == character:
            position = i
    return alphabet[(position + 13) % 26]

def rot13(rows):
    return ciphering(rows)

def writeFile(filename, content):
    with open(filename, 'w', encoding="UTF-8") as file:
        file.write(content)

if __name__ == "__main__":
    main()