# Christopher Monarrez M11P1

# Variables

# Defining Discount Function
def discount_calcs(quantity, price, discount_rate):
    price_total = (quantity * price)
    
    # Discount Amount Using Price total
    discount_amount = (price_total * (discount_rate / 100))

    # Discount Price Using Price Total
    discount_price = (price_total - discount_amount)

    return discount_amount, discount_price


# Calculations

# User INputs
quantity = int(input("Enter Quantity: "))
price = float(input("Enter Price: "))
discount_rate = float(input("Enter Discount Rate (Percentage %): "))

# Use Function Returning With Return in "discount_calcs"
discount_amount, discounted_price = discount_calcs(quantity, price, discount_rate)


# Display
print()
print("Quantity: ", quantity)
print("Price: ", price)
print("Discount Amount ", discount_amount)
print("Discounted Price: ", discounted_price)