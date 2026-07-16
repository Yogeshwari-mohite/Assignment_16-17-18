def Pattern (no):
    for i in range(5,1,-1):
        for j in range(1,i+1):
            print(j,end = " ")
        print()

def main():

    value = int(input("Enter Number:"))
    Pattern (value)

if __name__ == "__main__":
    main()