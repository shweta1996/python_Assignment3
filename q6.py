#wap to calculate the product of numbers between starting & ending point provided by user
start_num=int(input("Enter starting number: "))
end_num=int(input("Enter ending number: "))
total=1
for i in range(start_num,end_num+1):
    total*=i
print("The product of given starting number & ending number given by User: ", total)