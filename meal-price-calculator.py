# This meal calculator helps you quickly calculate the total cost of a meal,
# including sales tax, and determines the change due after payment.
# Description: The program has an if statement to determine if the balance is less than 0, if it is, 
# it display a message of "The payment amount you entered is less than the amount spent."

print()
print("==========================================")
print("MEAL CALCULATOR PROGRAM")
print("==========================================")
print()
print("Please enter the following information:")
print()

child_meal = float(input("What is the price of a child's meal? "))
adult_meal = float(input("What is the price of an adult's meal? "))
number_of_children = int(input("How many children are there? "))
number_of_adult = int(input("How many adults are there? "))

# compute the prices for both children and adult
children_price = child_meal * number_of_children
adult_price = adult_meal * number_of_adult

# Compute sub total
sub_total = children_price + adult_price
print()
print(f"Subtotal: ${sub_total:.2f}")
print()
tax_rate = float(input("What is the sales tax rate? "))
sales_tax = (tax_rate / 100) * sub_total
total = sub_total + sales_tax
print(f"Sales Tax: ${sales_tax:.2f}")
print(f"Total: ${total:.2f}")

print()
payment_amount = float(input("What is the payment amount? "))
balance = payment_amount - total
if balance < 0:
    print('The payment amount you entered is less than the amount spent.')
else :    
    print(f"Change: ${balance:.2f}")


