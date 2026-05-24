# how many vowels are present in given string
user_string="python programming"
vowels="aeiou"
vowel_list=0
for ch in user_string:
  if ch in vowels: 
   vowel_list=vowel_list+1
print("Vowel List: ", vowel_list)