# Name: Shivam Kumar
# Roll Number: RU-25-11366
# Unit: 4
# Question Number: 4.2

import csv
import json
import xml.etree.ElementTree as ET
from html import escape
from statistics import mean

records = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Aarav", "CSE", 88, "Pass"],
    [2, "Diya", "IT", 76, "Pass"],
    [3, "Kabir", "CSE", 91, "Pass"],
    [4, "Meera", "ECE", 67, "Pass"],
    [5, "Ishaan", "IT", 45, "Fail"],
    [6, "Anaya", "CSE", 82, "Pass"],
    [7, "Rohan", "ECE", 73, "Pass"],
    [8, "Sara", "IT", 95, "Pass"],
    [9, "Vivaan", "CSE", 58, "Pass"],
    [10, "Tara", "ECE", 39, "Fail"]
]

with open("students.csv", "w", newline="") as f:
    csv.writer(f).writerows(records)

with open("students.csv", newline="") as f:
    data = list(csv.DictReader(f))

for row in data:
    row["ID"] = int(row["ID"])
    row["Score"] = int(row["Score"])

cleaned = [r for r in data if r["Score"] >= 50]
scores = [r["Score"] for r in data]
groups = {}
for row in data:
    groups.setdefault(row["Branch"], []).append(row["Score"])

summary = {branch: {"mean": round(mean(vals), 2), "min": min(vals),
                    "max": max(vals), "count": len(vals)}
           for branch, vals in groups.items()}

with open("students.json", "w") as f:
    json.dump({"summary": summary, "qualified_records": cleaned}, f, indent=4)

root = ET.Element("Students")
for row in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root)
ET.ElementTree(root).write("students.xml", encoding="unicode")

html = "<html><head><title>Student Report</title></head><body><h2>Qualified Students</h2><table border='1'><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>"
for r in cleaned:
    html += "<tr>" + "".join(f"<td>{escape(str(r[k]))}</td>" for k in r) + "</tr>"
html += "</table></body></html>"
with open("students.html", "w") as f:
    f.write(html)

print("Mean:", round(mean(scores), 2), "Min:", min(scores), "Max:", max(scores))
print("Branch summary:", summary)
print("Qualified students:", len(cleaned))
print("Created students.csv, students.json, students.xml and students.html")
