def Check(num):

    if num > 0:
        print("Positive Number")

    elif num < 0:
        print("Negative Number")

    else:
        print("Zero")

value = int(input("Enter a Number:"))

Check(value)