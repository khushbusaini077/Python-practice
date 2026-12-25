"""
Operator:-
Logical operator
and 
or
not


"""
'''
age = 20
is_studnet=True
print(age>10 and is_studnet)
print(age<30 or is_studnet)
print(not is_studnet)
'''



"""
Identity operator :- point same memory location 

is - True (return true if both variable have same memory location )
is not - True (return true if both variable have different memory location)
"""
'''
a = [1,2,3]
b=a
c=[2,3,4]
print(a is b)
print(b is c)
'''

p=10
q=10
print(p is q) # 
print(p is not q) #having same assign value but not having same memory location


ac = [1,2,3]
bc = ac
cc =[1,2,3]
print(ac is bc)
print(ac is cc)
print(ac is not cc)


"""Memborship operator:- it is used to check whether a value is present in a sequence (list,tuple,set etc) , or not


in :-value is present in sequence 
not in:- value is not present in sequence
"""
vegetable = ['Karela','Aloo','Tamatar']
print('Aloo' in vegetable)
print('Bengan' in vegetable)
print('Tamatar' not in vegetable)



"""
Summmary:-
1. Arithmatic :- math calculation
2. Comparison :- comapare value
3. Logical :- combine
4. Assignment :- assign values
5. Identity ;- object memory location
6. Memborship :- value exist in sequeces


"""