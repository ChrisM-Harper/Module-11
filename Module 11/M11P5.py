# Christopher Monarrez M11P5

# Variables
total = 0
tax = 0

# Defining Item Compute Total Function
def item_compute_calc(quantity, price):
    # Global Var for Total and Tax
    global total, tax

    total = (quantity * price)
    tax = (total * .07)


# Calculations

# User Inputs
quantity = int(input("Enter Quantity: "))
price = float(input("Enter The Unit Price: "))

# Use Function
item_compute_calc(quantity, price)

# Display
print()
print("Total: ", total)
print("Tax: ", tax)
