# Program: Using list for a series of numbers and then calculate the sum, average, and the maximum of the number
# Author: Damilare Adewunmi

# keep the variable needed
list_of_numbers = [] 
number = 1
sum = 0

print("Enter a list of numbers, type 0 when finished.")

# loop as long as number is not 0
while number != 0:
    number = int(input("Enter number:\t"))
    list_of_numbers.append(number)

# keep the total number of numbers in the list
total_numbers = len(list_of_numbers) - 1   

# loop to calculate the sum of numbers in the list 
for num in list_of_numbers:
    sum += num    

# get the largest number using a loop
largest = list_of_numbers[0]
smallest = list_of_numbers[0]
for num in list_of_numbers:
    if num > largest:
        largest  = num
        
    if num > 0 and num < smallest:
        smallest = num    

# calculate the average number
average = sum / total_numbers    

# Output all the values
print(f"The sum of {total_numbers} numbers is: \t{sum}")
print(f"The average is:\t\t\t{average:.3f}")
print(f"The largest number is:\t\t{largest}")  
print(f"The smallest positive number is:{smallest}")    