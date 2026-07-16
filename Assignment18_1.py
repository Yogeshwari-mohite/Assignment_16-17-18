# map function are used

def main():

    Number = list(map(int,input("Number of Elements:").split()))
    print("List =",Number)

    total = sum(Number)
    print("Addition =",total)


if __name__ == "__main__":
    main()

