# Name: Sagar Kumar
# Roll Number: RU-25-11239
# Unit: 1
# Question Number: 1.3

print("===== STUDENT GRADEBOOK ANALYTICS =====")

# Accept number of students
n = int(input("Enter number of students: "))

students = []

# Accept student details
for i in range(n):

    print("\nEnter details of Student", i + 1)

    roll_no = input("Enter Roll Number: ")
    name = input("Enter Student Name: ")

    marks = []

    for j in range(4):
        mark = float(input("Enter marks of Subject " + str(j + 1) + ": "))

        while mark < 0 or mark > 100:
            print("Enter marks between 0 and 100.")
            mark = float(input("Enter marks again: "))

        marks.append(mark)

    # Packing marks into tuple
    student = (roll_no, name, tuple(marks))

    students.append(student)

# Convert list into nested tuple
students = tuple(students)

# Calculate results
results = []

for student in students:

    roll, name, marks = student

    total = sum(marks)
    percentage = total / 4

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    result = (roll, name, marks, total, percentage, grade)

    results.append(result)

# Display student results
print("\n========== STUDENT RESULTS ==========")

for result in results:

    roll, name, marks, total, percentage, grade = result

    print("\nRoll Number:", roll)
    print("Name:", name)
    print("Marks:", marks)
    print("Total:", total)
    print("Percentage:", round(percentage, 2), "%")
    print("Grade:", grade)

# Find topper and lowest scorer
topper = max(results, key=lambda x: x[4])
lowest = min(results, key=lambda x: x[4])

print("\n========== CLASS PERFORMANCE ==========")

print("Class Topper:", topper[1])
print("Topper Percentage:", round(topper[4], 2), "%")

print("Lowest Scorer:", lowest[1])
print("Lowest Percentage:", round(lowest[4], 2), "%")

# Subject-wise averages
print("\n========== SUBJECT AVERAGES ==========")

for i in range(4):

    total_marks = 0

    for result in results:
        total_marks += result[2][i]

    average = total_marks / n

    print("Subject", i + 1, "Average:", round(average, 2))

# Count students passing all subjects
pass_count = 0

for result in results:

    if all(mark >= 40 for mark in result[2]):
        pass_count += 1

print("\nStudents Passing All Subjects:", pass_count)

# Ranking according to percentage
ranking = sorted(results, key=lambda x: x[4], reverse=True)

ranked_names = tuple(result[1] for result in ranking)

print("\n========== STUDENT RANKING ==========")

for i, result in enumerate(ranking):

    print(i + 1, ".", result[1], "-", round(result[4], 2), "%")

print("\nRanked Tuple:", ranked_names)

print("\n===== PROGRAM COMPLETED =====")