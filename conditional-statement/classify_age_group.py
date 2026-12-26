def classify_age_group(age):
  if age<=12 and age>0:
    print("Child")
  elif age<=17:
    print("Teenager")
  elif age<=59:
    print("Adult")
  else:
    print("senior")

classify_age_group(8)
classify_age_group(15)
classify_age_group(30)