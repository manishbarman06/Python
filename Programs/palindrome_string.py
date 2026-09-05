# Palindrome using Slicing
print("--- Palindrome using Slicing ---")
try:
    txt = input("Enter string: ")

    if txt == txt[::-1]:
        print("Palindrome String")
    else:
        print("Not Palindrome String")

except ValueError:
    print("ERROR: Invalid input!")


# Palindrome using Loop
print("\n--- Palindrome using Loop ---")
try:
    txt = input("Enter string: ")
    revTxt = ""

    for char in txt:
        revTxt = char + revTxt

    if revTxt == txt:
        print("Palindrome String")
    else:
        print("Not Palindrome String")

except ValueError:
    print("ERROR: Invalid input!")