#wap to allows user to search for a character in string
user_string=input("Enter string: ")
search_char=input("Enter character to search: ")
if search_char in user_string:
  print("matched")
else:
  print("Not matched")