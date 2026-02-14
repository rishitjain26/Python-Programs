purchase = int(input("Enter the purchase amount: "))

if purchase > 5000:
    discount = (purchase * 20) / 100
elif purchase > 3000:
    discount = (purchase * 10) / 100
else:
    discount = 0

final_price = purchase - discount

print("Discount:", discount)
print("Final Price:", final_price)