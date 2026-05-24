#text="knowyourself",find &  print first character that repeats
text="knowyourself"
first_char=""
for ch in text:
    if ch in first_char:
      print("first repeated character is: ", ch)
    first_char=first_char+ch