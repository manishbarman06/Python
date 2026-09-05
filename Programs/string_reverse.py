# Using Slicing [usually fastest way to reverse a string]
print("--- Using Slicing ---")
try:
    str = input("Enter string: ")
    reverseStr = str[::-1]

    print(f"Reversed String: {reverseStr}")

except ValueError:
    print("ERROR: Invalid input!")


# Using Loop
print("\n--- Using Loop ---")
try:
    str = input("Enter string: ")
    reverseStr = ""

    for char in str:
        reverseStr = char + reverseStr

    print(f"Reversed String: {reverseStr}")

except ValueError:
    print("ERROR: Invalid input!")