# Question 9: Calculate a number's factorial and digit sum, then check divisibility.
# Approach: Build the factorial and sum from 1 through n, then test the remainder.

#num9
n = int(input("Enter one number"))

if n < 1:
    print("Please enter a number greater than 0.")
else:
    fact = 1
    total = 0

    for i in range(1, n + 1):
        fact *= i
        total += i

    if fact % total == 0:
        print(f"Factorial is {fact}, Sum is {total}. {fact} is divisible by {total}.")
    else:
        print(f"Factorial is {fact}, Sum is {total}. {fact} is not divisible by {total}.")
# Question 10: Manage a shopping cart with add/remove commands and print its bill.
# Approach: Update the cart from each command, then total the prices of its items.

#num10
store = {'apple': 0.5, 'bread': 2.0, 'milk': 1.5}
cart = []

while True:
    product = input("Enter command (add item / remove item / done): ").lower()

    if product == "done":
        break

    parts = product.split()
    if len(parts) != 2:
        print("Invalid command. Use: add item / remove item / done")
        continue

    action, item = parts

    if action == "add":
        if item in store:
            cart.append(item)
        else:
            print(f"Error: {item} is not in the store.")
    elif action == "remove":
        if item in cart:
            cart.remove(item)
        else:
            print(f"Error: {item} is not in your cart.")
    else:
        print("Unknown product. Use add, remove, or done.")

total = 0
for product in cart:
    total += store[product]

print(f"Total Bill: ${round(total, 2)}")
