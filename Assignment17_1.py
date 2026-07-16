import Arithmetic

a = int(input("Enter First Number:"))
b = int(input("Enter Second Number:"))


Ret = Arithmetic.Add(a,b)
print("Addition is", Ret)

Ret = Arithmetic.Sub(a,b)
print("Subtraction is", Ret)

Ret = Arithmetic.Multi(a,b)
print("Multiplication is", Ret)

Ret = Arithmetic.Div(a,b)
print("Division is", Ret)
