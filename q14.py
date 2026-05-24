#wap to check string enetered by user is palindrome or not
str=input("Enter string: ")
reverse=""
for i in range(len(str)-1,-1,-1):
    reverse=reverse+str[i]
if reverse==str:
    print(f"Given string '{str}' is palindrome")
else:
    print(f"Given string '{str}' is not palindrome")