# Pure number reversing 
print("--- Pure number reversing ---")
try:
    num = int(input("Enter number: "))
    revNum = 0

    while num > 0:
        revNum = (revNum * 10) + (num % 10)
        num //= 10

    print(f"Reversed Number: {revNum}")

except ValueError:
    print("ERROR: Invalid input!")

# Convert number into string then applying slicing 
print("\n--- Converting number into string then applying Slicing ---")
try:
    num = int(input("Enter number: "))
    num_str = str(num)
    
    print(f"Reversed Number: {num_str[::-1]}")

except ValueError:
    print("ERROR: Invalid input!")

