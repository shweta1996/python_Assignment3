#fibannoci series
num=int(input("Enter number: "))
a=0
b=1
for _ in range(num):
    print(a, end=' ')
    a=b
    b=a+b