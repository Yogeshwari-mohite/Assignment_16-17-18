num = int(input("Enter Number:"))
sum = 0

for i in range (1,num):
    if num % i == 0:
        print(i)
        sum = sum + i
    

print("Sum of Factors is",sum)