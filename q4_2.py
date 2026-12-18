 
# Question 4.2: Structured Data ETL Pipeline

import csv
import json
import xml.etree.ElementTree as ET

# Sample student data
students = [
    {"ID": "101", "Name": "Rahul", "Branch": "CSE", "Score": 85, "Status": "Pass"},
    {"ID": "102", "Name": "Priya", "Branch": "IT", "Score": 92, "Status": "Pass"},
    {"ID": "103", "Name": "Amit", "Branch": "CSE", "Score": 65, "Status": "Pass"},
    {"ID": "104", "Name": "Sneha", "Branch": "ECE", "Score": 78, "Status": "Pass"},
    {"ID": "105", "Name": "Rohit", "Branch": "IT", "Score": 55, "Status": "Fail"},
    {"ID": "106", "Name": "Neha", "Branch": "CSE", "Score": 88, "Status": "Pass"},
    {"ID": "107", "Name": "Karan", "Branch": "ECE", "Score": 72, "Status": "Pass"},
    {"ID": "108", "Name": "Anjali", "Branch": "IT", "Score": 95, "Status": "Pass"},
    {"ID": "109", "Name": "Vikas", "Branch": "CSE", "Score": 60, "Status": "Fail"},
    {"ID": "110", "Name": "Pooja", "Branch": "ECE", "Score": 80, "Status": "Pass"}
]

# Step 1: Create CSV file
with open("students.csv", "w", newline="") as file:

    fieldnames = ["ID", "Name", "Branch", "Score", "Status"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(students)

print("CSV file created successfully.")

# Step 2: Read CSV file
with open("students.csv", "r") as file:

    reader = csv.DictReader(file)

    data = []

    for row in reader:
        row["Score"] = int(row["Score"])
        data.append(row)

print("\nStudent Records:")

for student in data:
    print(student)

# Step 3: Calculate statistics
scores = [student["Score"] for student in data]

mean_score = sum(scores) / len(scores)
minimum_score = min(scores)
maximum_score = max(scores)
total_students = len(scores)

print("\n----- SUMMARY STATISTICS -----")
print("Mean Score:", round(mean_score, 2))
print("Minimum Score:", minimum_score)
print("Maximum Score:", maximum_score)
print("Total Students:", total_students)

# Count students per branch
branch_count = {}

for student in data:
    branch = student["Branch"]
    branch_count[branch] = branch_count.get(branch, 0) + 1

print("\nStudents Per Branch:")

for branch, count in branch_count.items():
    print(branch, ":", count)

# Step 4: Filter records with score >= 70
filtered_data = [
    student for student in data
    if student["Score"] >= 70
]

print("\n----- FILTERED STUDENTS -----")

for student in filtered_data:
    print(student)

# Step 5: Export JSON file
with open("students.json", "w") as file:

    json.dump(filtered_data, file, indent=4)

print("\nJSON file created successfully.")

# Step 6: Export XML file
root = ET.Element("Students")

for student in filtered_data:

    student_element = ET.SubElement(root, "Student")

    for key, value in student.items():
        element = ET.SubElement(student_element, key)
        element.text = str(value)

tree = ET.ElementTree(root)

ET.indent(tree, space="    ")

tree.write("students.xml", encoding="utf-8", xml_declaration=True)

print("XML file created successfully.")

# Step 7: Export HTML file
html_content = """
<html>
<head>
<title>Student Report</title>
<style>
body {
    font-family: Arial;
    background-color: #f2f2f2;
    padding: 20px;
}
h2 {
    color: darkblue;
    text-align: center;
}
table {
    width: 100%;
    border-collapse: collapse;
    background-color: white;
}
th, td {
    border: 1px solid black;
    padding: 10px;
    text-align: center;
}
th {
    background-color: lightblue;
}
</style>
</head>
<body>
<h2>Student Performance Report</h2>
<table>
<tr>
<th>ID</th>
<th>Name</th>
<th>Branch</th>
<th>Score</th>
<th>Status</th>
</tr>
"""

for student in filtered_data:

    html_content += "<tr>"

    for key in ["ID", "Name", "Branch", "Score", "Status"]:
        html_content += f"<td>{student[key]}</td>"

    html_content += "</tr>"

html_content += """
</table>
</body>
</html>
"""

with open("students.html", "w") as file:
    file.write(html_content)

print("HTML report created successfully.")

print("\nAll files generated successfully!")
