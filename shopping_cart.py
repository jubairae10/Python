item = input("Enter the item you want to add to the shopping cart: ")
quantity = input("Enter the quantity of the item: ")
quantity = int(quantity)
price = input("Enter the price of the item: ")
price = float(price)

total_cost = quantity * price
print(f"The total cost of {quantity} {item}(s) is: ${total_cost:.3f}")