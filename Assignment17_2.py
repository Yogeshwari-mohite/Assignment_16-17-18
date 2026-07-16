def Pattern (no):
    for i in range(5):
        for j in range(5):
            print("*",end = "\t")
        print()

def main():

    value = int(input("Enter Number:"))
    Pattern (value)

if __name__ == "__main__":
    main()




