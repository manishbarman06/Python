try:
    num = int(input("Enter number: "))
    temp = num
    revNum = 0

    while temp > 0:
        revNum = (revNum * 10) + (temp % 10)
        temp //= 10

    if revNum == num:
        print("Palindrome Number")
    else:
        print("Not Palindrome Number")

except ValueError:
    print("ERROR: Invalid input!")