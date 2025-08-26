print("Welcome To Our Restaurant..!!")
print("Here is the menu:")
menu = {
    "Pizza": 40,
    "Burger": 60,
    "Pasta": 50,
    "Salad": 70,
    "Coffee": 80,
}
for item in menu:
    print(f"{item}: RS.{menu[item]}")

orders = []

order = input("Enter the item you want to order:").capitalize()
if order in menu:
    print(f"Order of {order} has been added to your cart.")
    orders.append(order)
else:
    print("Sorry, we don't have that item on the menu.")


ord = input("Do you have anything else to order? (yes/no): ").lower()   
while(ord == "yes"):
    order = input("Enter the item you want to order:").capitalize()
    if order in menu:
        print(f"Order of {order} has been added to your cart.")
        orders.append(order)
    else:
        print("Sorry, we don't have that item on the menu.")
    ord = input("Do you have anything else to order? (yes/no): ").lower()


amount = 0
for item in orders:
    amount += menu[item]

for items in orders:
    print("You have ordered",items)

print("The total amount of your order is:",(amount))

