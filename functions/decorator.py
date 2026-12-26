def my_decorator(func):
  def wrapper():
    print("Something is happing before the function is called")
    func()
    print('Something is happing after the function is called')

  return wrapper

@my_decorator
def say_hello():
  print("Hello")

say_hello()



'''
yield keyword is used in generators

lambda function :- without defining name
#code:-   lambda argument:expression condition
'''

add_ten = lambda x:x+10
print(add_ten(5))