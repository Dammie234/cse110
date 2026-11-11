# Practice Working with File
# Author: Damilare Adewunmi

with open("hr_system.txt", "r") as file:
    # Read the contents of the file
    next(file)  # Skip the header line
    for line in file:
        parts = line.strip().split(" ")  # Split the line into parts based on spaces
        if len(parts) == 4:  # Ensure there are exactly four parts (name, id, job_title, salary)
            name = parts[0]
            id_number = parts[1]
            job_title = parts[2]
            salary = float(parts[3].strip())
            
            pay_amount = salary / 24
            
            if job_title.lower() == "engineer":
                pay_amount += 1000  # increase pay for engineers

            # Print the information in a formatted way
            print(f"{name} (ID: {id_number}) - {job_title}: ${pay_amount:.2f}")