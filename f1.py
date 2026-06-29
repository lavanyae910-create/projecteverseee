# Student Performance Prediction

name = input("Enter student name: ")

attendance = float(input("Enter attendance percentage: "))
internal_mark = float(input("Enter internal mark (out of 25): "))
external_mark = float(input("Enter external mark (out of 75): "))

# Total mark
total = internal_mark + external_mark

# Percentage
percentage = (total / 100) * 100

# Grade calculation
if percentage >= 90 and attendance >= 90:
    grade = "A+"
    performance = "Excellent"

elif percentage >= 80:
    grade = "A"
    performance = "Very Good"

elif percentage >= 70:
    grade = "B"
    performance = "Good"

elif percentage >= 60:
    grade = "C"
    performance = "Average"

elif percentage >= 50:
    grade = "D"
    performance = "Needs Improvement"

else:
    grade = "F"
    performance = "Fail"

# Output
print("\n----- Student Performance Report -----")
print("Student Name :", name)
print("Attendance   :", attendance, "%")
print("Internal Mark:", internal_mark)
print("External Mark:", external_mark)
print("Percentage   :", percentage, "%")
print("Grade        :", grade)
print("Performance  :", performance)