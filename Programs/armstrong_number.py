'''
ARMSTRONG NUMBER
'''
try: 
    n = int(input("Enter number: "))

    if n < 0:
        print("Not an Armstrong Number!")
    else:
        digits = str(n)
        power = len(digits)
        total = 0

        for digit in digits:
            total += int(digit) ** power

        if total == n:
            print("Armstrong Number")
        else:
            print("Not an Armstrong Number!")

except ValueError:
    print("ERROR: Invalid input!")
