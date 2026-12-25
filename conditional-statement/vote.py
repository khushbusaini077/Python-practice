"""
Conditional statement:-
if condition:
  statement
  else:
    statment
"""


#age>18 can give vote
#otherwise not 
age = int(input("Enter your Age:"))
if age <=0:
  print("Invalid age")
elif (age >18 and age <100):
  print("Eligible for voting")
else:
  print("Not eligible for voting")
