# Purpose: Calculate tire volume and record tire information in a log file.
# Author: Damilare Adewunmi
# Date: 2024-06-05
# Creativity: The program not only calculates tire volume but also logs the information with a timestamp for future reference. It has well-structured input validation and user-friendly prompts.

import math
from datetime import datetime


def get_positive_number(prompt):
    """Request a positive number and validate the user's input."""
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("Please enter a number greater than zero.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")

width = get_positive_number("Enter the tire width (in mm): ")
aspect_ratio = get_positive_number("Enter the aspect ratio (as a percentage): ")
diameter = get_positive_number("Enter the wheel diameter (in inches): ")

# Calculate the tire volume in liters
volume = (math.pi * width**2 * aspect_ratio * (width * aspect_ratio + 2540 * diameter)) / 10000000000

print(f"The approximate tire volume is {volume:.2f} liters.")

# Get the current date in YYYY-MM-DD format
current_date = datetime.now(tz=None).strftime("%Y-%m-%d")

# Append the tire information to volumes.txt
with open("volumes.txt", "a", encoding="utf-8") as log_file:
    log_file.write(
        f"Date: {current_date}\n"
        f"Width: {width:g} mm\n"
        f"Aspect Ratio: {aspect_ratio:g}%\n"
        f"Diameter: {diameter:g} inches\n"
        f"Volume: {volume:.2f} liters\n"
        f"{'-' * 30}\n"
    )