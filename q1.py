#Write a Python program to print all odd and even numbers from 1 to 20. 
for num in range(1,21,1):  
    if num % 2 == 0:
        print(f"{num} is Even")
    else:
        print(f"{num} is Odd")
