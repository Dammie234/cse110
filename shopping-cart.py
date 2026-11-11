# Program: Program for a Shopping Cart
# Author: Damilare Adewunmi
# Description: A program that stores a list of products in a shopping cart along with their prices.
#Creativity: The program includes a welcome banner, clear status messages, and prevents invalid selections when adding, viewing, removing, or calculating items in the shopping cart.

print("="*70)
print("                Welcome to the Shopping Cart Program!          ")
print("="*70)
print()
# Assign variables
products = []
prices = []


# Loop to repeat the menu
display_menu = True
while display_menu:
    # Display the menu
    print()
    print("Please select one of the following:")
    print("1. Add item")
    print("2. View cart")
    print("3. Remove item")
    print("4. Compute total")
    print("5. Quit")
    print()
    
    # collect the request
    request = int(input("Please enter an action:\t"))
    
    if request == 1:
        # Add Item section
        # Collect the item
       item = input("What item would you like to add?\t")
        # collect the price of the item    
       price = float(input(f"What is the price of '{item}'?\t\t"))
        # add the item collected to the list    
       products.append(item) 
        # add the price of the item to another list    
       prices.append(price)
       print(f"'{item}' has been added to the cart.")
    
    elif request == 2:
        # View Cart section
        # Before displaying the caart, check there is item
        if len(products) > 0:
            # If there are items in the list, display them
            print("The contents of the shopping cart are:")
            # Loop through the items
            for index in range(len(products)):
                print(f"{index + 1}. {products[index]} - ${prices[index]:.2f}")
        
        else:
            print("There are no items in the cart. ") 
            print("Enter 1 from the menu to add an item")       
        
    elif request == 3:
        # Remove item section
        # Check if there items in the list
        if len(products) > 0:
            # Display the contents of the list
            print("The contents of the shopping cart are:")
            # Loop through the list using a number to identify them
            for index in range(len(products)):
                print(f"{index + 1}. {products[index]} - ${prices[index]:.2f}")
                
            # request item to be removed 
            item_number = int(input("Which item would you like to remove?\t"))
            # Check if item number exist
            if item_number >= 1 and item_number <= len(products):
                # get index number
                index = item_number - 1
                # remove from products and prices with the index number
                products.pop(index)
                prices.pop(index)  
                
                print("Item successfully removed") 
            else:
                print("Sorry, that is not a valid item number.")     
        else:
            print("There are no items in the cart.") 
            print("Enter 1 from the menu to add an item.")    
        
    elif request == 4:
        # compute total section
        # check if there items in the list
        if len(products) > 0:
            # Start the total at zero for every new calculation
            total = 0.0
            # display all items from the list
            for price in prices:
                # sum all the prices
                total += price
            print(f"The total price of the items in the shopping cart is ${total:.2f}")    
        else: 
            print("There are no items in the cart.") 
            print("Enter 1 from the menu to add an item.")      
        
    elif request == 5:
        # quit program
        print("Thank you. Goodbye.")
        display_menu = False
        products = []
        prices = []
    else:
        print("You have provided an invalid input")     
             


