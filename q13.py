#wap to count the total number of character in string given by user
user_string=input("Enter string: ")
count=0
for i in range(len(user_string)):
    count=count+1
print("Total number of character is: ", count)