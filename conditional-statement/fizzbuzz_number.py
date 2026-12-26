def fizzbuzz_number(num):
  if num % 3==0 and num %5==0:
    print("FizzBuzz")
  elif num %3==0:
    print("Fizz")
  elif num %5==0:
    print("Buzz")
  else:
    print("Not divisible by 3 or 5!!")
fizzbuzz_number(30)
fizzbuzz_number(6)
fizzbuzz_number(10)
fizzbuzz_number(43)