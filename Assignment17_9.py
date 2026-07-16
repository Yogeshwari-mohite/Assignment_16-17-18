def Countdigit(no):
    count = 0

    while no > 0:
        count = count + 1
        no = no // 10

    return count

def main ():
    value = int(input("Enter a Number:"))

    Ret = Countdigit(value)
    print("Number of Digits is:",Ret)

if __name__ == "__main__":
    main()
