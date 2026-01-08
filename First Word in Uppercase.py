s = input()

first_word_end_index = 0

for char in s:
    if char == " ":
       break
    else:
       first_word_end_index = first_word_end_index + 1

first_word = s[0:first_word_end_index]
first_word_upper_case = first_word.upper()
output = first_word_upper_case + s[first_word_end_index:]
print(output)