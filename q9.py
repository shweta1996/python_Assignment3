#wap to find greatest character from string "python"
str="python"
greatest_char=str[0]
for i in range(len(str)):
    if str[i]>greatest_char:
        greatest_char=str[i]
        print(greatest_char)