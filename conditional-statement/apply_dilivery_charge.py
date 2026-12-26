def apply_delivery_charge(amount):
    if amount <= 200:
        amount = amount + 50
    elif amount <= 500:
        amount = amount + 100
    else:
        amount = amount

    return amount

print(apply_delivery_charge(200))
print(apply_delivery_charge(250))
print(apply_delivery_charge(600))