'''my_list = [1,2,2,4,"hello",True]
print(my_list)


my = list((1,2,3,4,"Hello","khushbu"))
print(my)

#accessing
print(my_list[0])

str = "Khushbu "
print(str*3)

l1= [1,2,3]
l2=[3,4,5]
print(l1 + l2)
print(l1 * 5)

l3 = l1.copy()
print(l3)
l1[0] = 100
print(l1)
print(l3)

'''

"""
OPERATION IN LIST:- 
1. append():- add element by default in ending
2. .extend() :- 
3. .insert(index,value)
4. .remove(value)
5. .pop(index)
6. .clear()
7. .index(element)
8. count(element)
9. .sort()
10. .reverse()
11. .copy()
12. max(list)
13. min(list)

"""
l = [1,2,3]
l.append(4)
print(l)

l1 = [2,3,4]
l.extend(l1)
print(l)


l.insert(4,7)
print(l)

l.remove(4)
print(l)

popped  = l.pop(5)
print(popped)


l.clear()
print(l)

l = [10,20,40,30]
index = l.index(10)
print(index) #index number show

print(l.count(10))
l.sort()
print(l)
l.reverse()
print(l)

l7 = l.copy()
print(l7)

print(max(l7))
print(min(l7))

#commond element
a = [1,2,3]
b = [3,5,6]
s1 = set(a)
s2 = set(b)
s3 = s1.intersection(s2)
print(list(s3))


#nested list
#list under list

#list creating usign range
number  = list(range(1,101,1))
print(number)

#list comprehension
