#wap filter out all vowels & consonants form user input(string)
user_string=input("Enter string: ")
vowels="aeiouAEIOU"
vowel_list=""
consonants_list=""

for  ch in user_string:
  if ch in vowels: 
   vowel_list=vowel_list+ch
  elif ch!=" ":
    consonants_list=consonants_list+ch
print("Vowel List: ", vowel_list)
print("Consonants List: ",consonants_list)