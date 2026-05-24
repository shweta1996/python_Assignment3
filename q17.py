#wap to find duplicate character from string eneterd by user
user_string=input("Enter String: ")
duplicate_char=input("Enter character to find: ")
count=""
for i in user_string:
    if i==duplicate_char:
        count+=i
print(count)