def classify_character(letter):
  if letter>='A' and letter<='Z':
    print("Upper case")
  elif letter>='a' and letter<='z':
    print("lower case")
  elif letter>='0' and letter<='9':
    print("Digit")
  else:
    print("Special symbol")

classify_character('A')
classify_character('x')
classify_character('6')
classify_character('$')