# Program 2: Student Marks and Grade

m1 = float(input("Enter marks of Subject 1: "))
m2 = float(input("Enter marks of Subject 2: "))
m3 = float(input("Enter marks of Subject 3: "))
m4 = float(input("Enter marks of Subject 4: "))
m5 = float(input("Enter marks of Subject 5: "))

total = m1 + m2 + m3 + m4 + m5
per = (total / 500) * 100

if per >= 80:
    grade = "A"
elif per >= 60:
    grade = "B"
elif per >= 50:
    grade = "C"
elif per >= 35:
    grade = "D"
else:
    grade = "Fail"

print("Total Marks:", total)
print("Percentage:", per, "%")
print("Grade:", grade)
