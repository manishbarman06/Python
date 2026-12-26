"""
Count Vowels, Consonants, Digits, and Words
"""
try:
    txt = input("Enter a string: ")
    vowels = 0; consonants = 0; digits = 0;

    for ch in txt.lower():
        if ch in "aeiou": # for Vowels
            vowels += 1
        elif ch.isalpha(): # for Alphabets
            consonants += 1
        elif ch.isdigit(): # for Digits
            digits += 1
        
    words = len(txt.split())

    print(f"Vowels: {vowels}")
    print(f"Consonants: {consonants}")
    print(f"Digits: {digits}")
    print(f"Words: {words}")

except ValueError:
    print("ERROR: Invalid input!")

