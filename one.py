try:
    n = float(input("enter a number: "))

    if n == 0:
        print(f"your number is zero")
    elif n > 0:
        print(f"your number is postive")
    else:
        print(f"your number is neagtive")

except ValueError:
    print("enter a valid number")