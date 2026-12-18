 
# Question 5.2: Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Step 1: Create Student DataFrame
data = {
    "Name": [
        "Rahul", "Priya", "Amit", "Sneha", "Rohit",
        "Neha", "Karan", "Anjali", "Vikas", "Pooja",
        "Arjun", "Riya", "Manish", "Kavya", "Raj",
        "Simran", "Aman", "Isha", "Varun", "Meena"
    ],

    "Python": [85, 92, 65, 78, 55, 88, 72, 95, 60, 80,
               75, 90, 68, 82, 58, 96, 73, 87, 62, 91],

    "Java": [80, 88, 70, 75, 60, 90, 78, 92, 65, 85,
             72, 89, 67, 80, 55, 94, 76, 83, 64, 90],

    "Maths": [75, 95, 60, 82, 50, 85, 70, 98, 58, 88,
              80, 92, 65, 86, 52, 97, 74, 89, 61, 93],

    "English": [88, 90, 72, 85, 65, 92, 80, 96, 68, 87,
                78, 94, 70, 84, 60, 98, 82, 91, 66, 95],

    "Science": [82, 94, 68, 80, 58, 89, 75, 97, 62, 86,
                77, 91, 69, 83, 56, 95, 79, 88, 63, 92]
}

df = pd.DataFrame(data)

print("----- STUDENT DATA -----")
print(df)

# Step 2: Calculate Subject Averages
subjects = ["Python", "Java", "Maths", "English", "Science"]

averages = df[subjects].mean()

print("\n----- SUBJECT AVERAGES -----")
print(averages)

# Step 3: Calculate Total Scores
df["Total"] = df[subjects].sum(axis=1)

# Calculate Percentage
df["Percentage"] = df["Total"] / len(subjects)

# Step 4: Assign Grades
def calculate_grade(percentage):

    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"


df["Grade"] = df["Percentage"].apply(calculate_grade)

print("\n----- STUDENT RESULTS -----")
print(df[["Name", "Total", "Percentage", "Grade"]])

# Step 5: Calculate Grade Distribution
grade_counts = df["Grade"].value_counts().reindex(
    ["A", "B", "C", "D", "F"], fill_value=0
)

print("\n----- GRADE DISTRIBUTION -----")
print(grade_counts)

# Step 6: Bar Chart
plt.figure(figsize=(9, 6))

bars = plt.bar(
    subjects,
    averages,
    color=["blue", "green", "orange", "purple", "red"],
    label="Average Marks"
)

plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 110)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()

# Add value labels
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 1,
        f"{height:.1f}",
        ha="center"
    )

plt.tight_layout()
plt.savefig("subject_bar_chart.png", dpi=300)
plt.show()

# Step 7: Pie Chart
plt.figure(figsize=(8, 8))

explode = [0.1, 0, 0, 0, 0]

plt.pie(
    grade_counts,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90,
    shadow=True
)

plt.title("Student Grade Distribution")
plt.legend(title="Grades")
plt.tight_layout()
plt.savefig("grade_pie_chart.png", dpi=300)
plt.show()

# Step 8: Histogram
plt.figure(figsize=(9, 6))

plt.hist(
    df["Percentage"],
    bins=6,
    color="skyblue",
    edgecolor="black",
    label="Student Percentages"
)

plt.title("Distribution of Overall Student Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()

plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.show()

# Step 9: Final Output
print("\nAll Charts Saved Successfully!")
print("1. subject_bar_chart.png")
print("2. grade_pie_chart.png")
print("3. percentage_histogram.png")
