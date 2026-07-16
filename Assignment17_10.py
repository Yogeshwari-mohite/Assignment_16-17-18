def Adddigit(no):
    sum = 0

    while no > 0:
        digit = no % 10
        sum = sum + digit
        no = no // 10
    return sum

def main ():
    value = int(input("Enter a Number:"))
    Ret = Adddigit(value)
    print("Sum of Digits is:",Ret)

if __name__ == "__main__":
    main()
