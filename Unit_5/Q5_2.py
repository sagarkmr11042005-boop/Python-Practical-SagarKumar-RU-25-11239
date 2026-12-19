# Name: Sagar Kumar
# Roll Number: RU-25-11239
# Unit: 5
# Question Number: 5.2

import pandas as pd
import matplotlib.pyplot as plt
import os


# Get current file location
script_folder = os.path.dirname(os.path.abspath(__file__))

# Create Charts folder inside Unit_5
charts_folder = os.path.join(script_folder, "Charts")

os.makedirs(charts_folder, exist_ok=True)


# Create student dataset
data = {
    "Student": [
        "Amit", "Rahul", "Priya", "Rohit", "Neha",
        "Ankit", "Sneha", "Karan", "Pooja", "Vikas",
        "Riya", "Arjun", "Simran", "Manish", "Kavya",
        "Deepak", "Nisha", "Varun", "Meena", "Ravi"
    ],

    "Python": [
        85, 78, 92, 65, 88, 72, 95, 80, 76, 90,
        84, 69, 91, 74, 87, 82, 79, 93, 68, 86
    ],

    "Java": [
        80, 75, 89, 70, 85, 78, 92, 83, 72, 88,
        81, 66, 90, 76, 84, 79, 73, 91, 71, 85
    ],

    "Maths": [
        90, 82, 95, 68, 86, 75, 98, 84, 79, 92,
        88, 72, 94, 78, 89, 85, 80, 96, 70, 87
    ],

    "DBMS": [
        78, 80, 91, 72, 84, 76, 94, 82, 75, 89,
        83, 70, 92, 77, 85, 81, 74, 95, 69, 86
    ],

    "Web": [
        88, 76, 93, 74, 90, 79, 96, 85, 78, 91,
        86, 71, 95, 80, 89, 83, 77, 94, 73, 87
    ]
}


# Create DataFrame
df = pd.DataFrame(data)

subjects = ["Python", "Java", "Maths", "DBMS", "Web"]


# Calculate total and average
df["Total"] = df[subjects].sum(axis=1)

df["Average"] = df[subjects].mean(axis=1)


# Calculate grades
def calculate_grade(average):

    if average >= 90:
        return "A+"

    elif average >= 80:
        return "A"

    elif average >= 70:
        return "B"

    elif average >= 60:
        return "C"

    elif average >= 40:
        return "D"

    else:
        return "F"


df["Grade"] = df["Average"].apply(calculate_grade)


# Display student report
print("\n===== STUDENT PERFORMANCE REPORT =====")

print(df.to_string(index=False))


# Subject-wise average
subject_average = df[subjects].mean()

print("\n===== SUBJECT-WISE AVERAGE =====")

print(subject_average)


# Chart 1: Bar Chart
plt.figure(figsize=(10, 6))

plt.bar(
    subject_average.index,
    subject_average.values,
    label="Average Marks"
)

plt.title("Subject-wise Average Marks")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")

plt.legend()
plt.grid(axis="y")

plt.savefig(
    os.path.join(charts_folder, "subject_bar_chart.png"),
    dpi=300
)

plt.show()


# Chart 2: Pie Chart
grade_count = df["Grade"].value_counts()

plt.figure(figsize=(8, 8))

plt.pie(
    grade_count.values,
    labels=grade_count.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Student Grade Distribution")

plt.savefig(
    os.path.join(charts_folder, "grade_pie_chart.png"),
    dpi=300
)

plt.show()


# Chart 3: Histogram
plt.figure(figsize=(10, 6))

plt.hist(
    df["Average"],
    bins=6,
    edgecolor="black",
    label="Student Average"
)

plt.title("Distribution of Student Average Marks")
plt.xlabel("Average Marks")
plt.ylabel("Number of Students")

plt.legend()
plt.grid(axis="y")

plt.savefig(
    os.path.join(charts_folder, "student_histogram.png"),
    dpi=300
)

plt.show()


# Save student report inside Unit_5
csv_file = os.path.join(
    script_folder,
    "student_performance.csv"
)

df.to_csv(csv_file, index=False)


# Final Summary
print("\n===== FINAL SUMMARY =====")

print("Total Students:", len(df))

print("Class Average:", round(df["Average"].mean(), 2))

print("Highest Average:", df["Average"].max())

print("Lowest Average:", df["Average"].min())

print("\nAll 3 Charts Saved Successfully!")

print("Student report saved successfully!")

print("Charts folder:", charts_folder)

print("CSV location:", csv_file)
