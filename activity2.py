print("enter a number (numerator) :")
num1 = int(input())
print("enter A number (denominator) :")
num2 = int(input())

if num1%num2 == 0 :
    print("\n" + str(num1) + "is divisible by" + str(num2))
else:
    print("\n" + str(num1) + "is not divisible by" + str(num2))