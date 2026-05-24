#given a string text="python" , calculate the sum of the indices of its character
# without using the range() & len() functions
text="python"
index=0
count=0
for ch in text:
    count=count+index
    index=index+1
print(count)
