"""
Function used in string:-   .function()

1. lower()
2. upper()
3. capatilise()
4. swapcase()

searching and replacing
.find(' ')
.replace(" befor ","after ")


spliting and joining
.split(",")
",".join(list)


checking method
.start(" a")
.end(" ")
.isalpha()

"""

str = input("Enter your name:")
print("lowecase:",str.lower())

#str1= input("Enter your name:").lower()
#print(str1)

print("capitalize:",str.capitalize())
#print(str1.capitalize())
print("swapcase:",str.swapcase())

print(str.replace("python","java"))