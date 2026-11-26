# Program to find a student from the csv file by their ID
import csv

def find_student_by_id(student_id):
    with open('students.csv', newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            try:
                if row['I-Number'] == student_id:
                    return row
            except KeyError:
                print("I-Number column not found in CSV row.")
                continue
    return None

def main():
    student_id = input("Enter the student I-Number: ")
    student = find_student_by_id(student_id)
    if student:
        print("Student found:")
        for key, value in student.items():
            print(f"{key}: {value}")
    else:
        print("Student not found.")

if __name__ == "__main__":
    main()