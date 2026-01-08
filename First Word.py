s = input()

first_word = " " 
num = 0

for char in s:
    num = num + 1
    if char == first_word:
      break
  
first_word_in_sentence = s[0:num]
print(first_word_in_sentence)