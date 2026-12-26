def check_leap_year(year):
  if year % 4==0:
    if year % 100 == 0:
      if year % 400==0:
        print("Leap Year")
      else:
        print("Not leap year")
    else:
      print("Leap year")

  else:
    print("Not Leap year")
      

check_leap_year(2024)
check_leap_year(1900)
