def main():

    Number = list(map(int,input("Number of Elements:").split()))
    print("List =",Number)

    n = int(input("Element of Search:"))

    frequency = Number.count(n)

    print("List = ",Number)
    print("Frequence of",n,"=",frequency)

if __name__ == "__main__":
    main()

