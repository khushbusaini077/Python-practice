def shopping_discount(price,discount):
  discount_amount = (price*discount)/100
  final_price = price - discount_amount
  return final_price

a = shopping_discount(1000,20)
print(a)