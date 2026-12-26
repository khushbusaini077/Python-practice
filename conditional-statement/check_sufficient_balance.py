def check_sufficient_balance(balance,amount):
  if balance>=amount:
    return True
  else:
    return False
print(check_sufficient_balance(1000,500))