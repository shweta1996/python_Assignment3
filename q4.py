#wap to check number (user input) is prime or not
num=int(input("Enter number: "))
prime=num>1
for i in range(2,num):
    if num%i==0:
        prime=False
print('Prime' if prime else 'Not Prime')

