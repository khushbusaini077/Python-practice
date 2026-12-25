profile = {
  'name':'raju','age':10
,'salary':20000}
print(profile)
age = profile.get('age')
print(age)

keys = profile.keys()
print(list(keys))
values = profile.values()
print(list(values))

#item



#list comprehension
square = {x: x*x for x in range(1,8)}
print(square)