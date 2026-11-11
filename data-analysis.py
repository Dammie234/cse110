# Purpose: Data analysis program to analyze and visualize data from a CSV file. The program reads data from a CSV file, performs calculations, and generates visualizations to help understand the data better. It as well provides insights into the data by calculating averages, maximums, and minimums for specific years and countries of interest.
# Author: Damilare Adewunmi

overall_max_life_expectancy = None
overall_min_life_expectancy = None
overall_max_entity = None
overall_max_year = None
overall_min_entity = None
overall_min_year = None
interest_year_life_expectancy_total = 0.0
interest_year_entry_count = 0
interest_year_max_life_expectancy = None
interest_year_min_life_expectancy = None
interest_year_max_entity = None
interest_year_min_entity = None
interest_country_life_expectancy_total = 0.0
interest_country_entry_count = 0
interest_country_name = None
interest_country_max_life_expectancy = None
interest_country_min_life_expectancy = None
interest_country_max_year = None
interest_country_min_year = None


interest_year = int(input("Enter the year of interest: "))
interest_country = input("Enter the country of interest: ").strip()
with open("life-expectancy.csv", "r") as data_file:
    next(data_file)  # Skip the CSV header.
    for row in data_file:
        fields = row.strip().split(",")
        if len(fields) == 4:
            entity_name = fields[0].strip()
            record_year = int(fields[2].strip())
            life_expectancy = float(fields[3].strip())

            # None lets the first row initialize each extreme without assumed bounds.
            if overall_max_life_expectancy is None or life_expectancy > overall_max_life_expectancy:
                overall_max_life_expectancy = life_expectancy
                overall_max_entity = entity_name
                overall_max_year = record_year

            if overall_min_life_expectancy is None or life_expectancy < overall_min_life_expectancy:
                overall_min_life_expectancy = life_expectancy
                overall_min_entity = entity_name
                overall_min_year = record_year

            # Track the total and extremes separately for the requested year.
            if record_year == interest_year:
                interest_year_life_expectancy_total += life_expectancy
                interest_year_entry_count += 1

                if interest_year_max_life_expectancy is None or life_expectancy > interest_year_max_life_expectancy:
                    interest_year_max_life_expectancy = life_expectancy
                    interest_year_max_entity = entity_name

                if interest_year_min_life_expectancy is None or life_expectancy < interest_year_min_life_expectancy:
                    interest_year_min_life_expectancy = life_expectancy
                    interest_year_min_entity = entity_name

            if entity_name.lower() == interest_country.lower():
                interest_country_name = entity_name
                interest_country_life_expectancy_total += life_expectancy
                interest_country_entry_count += 1

                if interest_country_max_life_expectancy is None or life_expectancy > interest_country_max_life_expectancy:
                    interest_country_max_life_expectancy = life_expectancy
                    interest_country_max_year = record_year

                if interest_country_min_life_expectancy is None or life_expectancy < interest_country_min_life_expectancy:
                    interest_country_min_life_expectancy = life_expectancy
                    interest_country_min_year = record_year

    if overall_max_life_expectancy is None:
        print("No life expectancy data was found.")
    else:
        print(f"The overall maximum life expectancy was {overall_max_life_expectancy:.3f} from {overall_max_entity} in {overall_max_year}.")
        print(f"The overall minimum life expectancy was {overall_min_life_expectancy:.3f} from {overall_min_entity} in {overall_min_year}.")

        print()
        print(f"Data for the year {interest_year}:")
        if interest_year_entry_count > 0:
            average_life_expectancy = interest_year_life_expectancy_total / interest_year_entry_count
            print(f"The average life expectancy was {average_life_expectancy:.3f}.")
            print(f"The maximum life expectancy was {interest_year_max_life_expectancy:.3f} from {interest_year_max_entity}.")
            print(f"The minimum life expectancy was {interest_year_min_life_expectancy:.3f} from {interest_year_min_entity}.")
        else:
            print(f"No life expectancy data was found for {interest_year}.")

        print()
        if interest_country_entry_count > 0:
            average_country_life_expectancy = interest_country_life_expectancy_total / interest_country_entry_count
            print(f"Data for {interest_country_name}:")
            print(f"The average life expectancy was {average_country_life_expectancy:.3f}.")
            print(f"The maximum life expectancy was {interest_country_max_life_expectancy:.3f} in {interest_country_max_year}.")
            print(f"The minimum life expectancy was {interest_country_min_life_expectancy:.3f} in {interest_country_min_year}.")
        else:
            print(f"No life expectancy data was found for {interest_country}.")
