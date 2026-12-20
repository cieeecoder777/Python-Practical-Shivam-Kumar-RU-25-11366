# Name: Shivam Kumar
# Roll Number: RU-25-11366
# Unit: 5
# Question Number: 5.2

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["Aarav","Diya","Kabir","Meera","Ishaan","Anaya","Rohan","Sara","Vivaan","Tara",
             "Arjun","Ira","Reyansh","Myra","Advik","Kiara","Ayaan","Saanvi","Neil","Aisha"],
    "Python": [88,76,91,67,45,82,73,95,58,39,84,78,69,92,55,81,74,87,63,90],
    "DSA": [80,72,89,70,48,85,75,93,60,42,79,81,71,90,58,83,77,88,66,91],
    "AI": [85,79,94,65,50,88,72,96,62,44,82,80,75,91,57,86,76,89,68,93],
    "Maths": [78,74,87,69,52,80,77,90,64,46,85,82,70,89,60,84,73,86,67,92],
    "English": [82,81,90,72,55,86,79,94,66,49,88,83,74,92,62,87,78,91,69,95]
}
df = pd.DataFrame(data)
subjects = ["Python", "DSA", "AI", "Maths", "English"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)
df["Grade"] = df["Percentage"].apply(lambda x: "A" if x >= 85 else "B" if x >= 70 else "C" if x >= 55 else "D" if x >= 40 else "F")

averages = df[subjects].mean()
print("Subject averages:\n", averages)
print("\nGrade distribution:\n", df["Grade"].value_counts())

fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(subjects, averages, label="Average marks")
ax.bar_label(bars, fmt="%.1f")
ax.set_title("Average Marks by Subject")
ax.set_ylabel("Average")
ax.set_ylim(0, 100)
ax.grid(axis="y", alpha=.3)
ax.legend()
fig.tight_layout()
fig.savefig("subject_average_bar.png", dpi=300)
plt.close(fig)

counts = df["Grade"].value_counts().sort_index()
fig, ax = plt.subplots(figsize=(7, 6))
ax.pie(counts, labels=counts.index, autopct="%1.1f%%",
       explode=[0.08 if i == counts.values.argmax() else 0 for i in range(len(counts))])
ax.set_title("Grade Distribution")
fig.tight_layout()
fig.savefig("grade_distribution_pie.png", dpi=300)
plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=7, edgecolor="black", label="Students")
ax.set_title("Student Percentage Distribution")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of students")
ax.grid(axis="y", alpha=.3)
ax.legend()
fig.tight_layout()
fig.savefig("percentage_histogram.png", dpi=300)
plt.close(fig)

df.to_csv("student_performance.csv", index=False)
print("Saved three chart PNG files and student_performance.csv")
