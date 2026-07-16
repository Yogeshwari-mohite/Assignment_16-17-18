def Pattern (no):
    for i in range(5,0,-1):
        for j in range(i):
            print("*",end = "\t")
        print()

def main():

    value = int(input("Enter Number:"))
    Pattern (value)

if __name__ == "__main__":
    main()




