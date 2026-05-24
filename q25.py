#given=01275623, print greatest character in this string
str="01275623"
greatest_char=str[0]
for i in range(len(str)):
    if str[i]>greatest_char:
        greatest_char=str[i]
print(greatest_char)