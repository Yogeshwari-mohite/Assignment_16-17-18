import MarvellousNum
def ListPrime(arr):
    sum = 0

    for i in arr:
        if MarvellousNum.ChkPrime(i):
            sum = sum + i

    return sum


def main():
    size = int(input("Enter number of element:"))

    data = []

    print("Enter elements:")
    for i in range(size):
        no = int(input())
        data.append(no)

    ans = ListPrime(data)
    print("Addition of prime number is:",ans)

if __name__ == "__main__":
    main()