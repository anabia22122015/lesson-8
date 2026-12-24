a = int(input("enter value 1 :"))
b = int(input("enter value 2 :"))
c = int(input("enter value 3 :"))

avg = (a + b + c) / 3
print("avg =", avg)

if avg > a and avg > b and avg > c:
    print("average is higher than",(a,b,c))

elif avg > a and avg > b :
    print("average is higher than",(a,b))

elif avg > b and avg > c :
    print("average is higher than",(b,c))

elif avg > a:
    print("average is higher than",(a))

elif avg > b :
    print("average is higher than",(b))

elif avg > c :
    print("average is higher than",(c))   

else:
    print("invalid input")

