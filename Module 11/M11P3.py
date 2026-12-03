# Christopher Monarrez M11P3

# Variables

# Defining Commission Calculation Function
def Commision_calc(sales):
    if sales > 100000:
        commission = (sales * .10)
    else:
        commission = (sales * .05)
    
    next_years_target = (sales * 1.05)

    return commission, next_years_target


# Calculations

# User Inputs
last_name = str(input("Enter Last Name: "))
sales = float(input("Enter Sales: "))

# Use Function
commission, next_years_target = Commision_calc(sales)


# Display
print()
print("Last Name: ", last_name)
print("Commission: ", commission)
print("Next Years Target: ", next_years_target)