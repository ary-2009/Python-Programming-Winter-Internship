# Calculate a student's total, percentage, and grade for five subjects.

# Each subject is assumed to be out of 100 marks.
subject_1 = float(input("Enter marks for subject 1 (out of 100): "))
subject_2 = float(input("Enter marks for subject 2 (out of 100): "))
subject_3 = float(input("Enter marks for subject 3 (out of 100): "))
subject_4 = float(input("Enter marks for subject 4 (out of 100): "))
subject_5 = float(input("Enter marks for subject 5 (out of 100): "))

# Add the marks and calculate the percentage out of 500.
total = subject_1 + subject_2 + subject_3 + subject_4 + subject_5
percentage = (total / 500) * 100

# Assign a grade based on the percentage.
if percentage >= 90:
    grade = "A"
elif percentage >= 80:
    grade = "B"
elif percentage >= 70:
    grade = "C"
elif percentage >= 60:
    grade = "D"
else:
    grade = "Fail"

print("Total marks:", total, "/ 500")
print("Percentage:", percentage, "%")
print("Grade:", grade)
