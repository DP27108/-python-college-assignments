# Assignment 07: Data Visualization using Pandas, Matplotlib, and Seaborn
# Keep this Python file and sample_data_assignment_07.csv in the same folder.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load the dataset
file_path = Path(__file__).parent / "sample_data_assignment_07.csv"
data = pd.read_csv(file_path)

# Display and inspect the dataset
print("Dataset:")
print(data)
print("\nDataset Information:")
print(data.info())
print("\nDescriptive Statistics:")
print(data.describe())

sns.set_theme(style="whitegrid")

# 1. Line Plot: marks of each student in Maths, Python, and Attendance
plt.figure(figsize=(10, 5))
plt.plot(data["Student"], data["Maths"], marker="o", label="Maths")
plt.plot(data["Student"], data["Python"], marker="o", label="Python")
plt.plot(data["Student"], data["Attendance"], marker="o", label="Attendance")
plt.title("Student-wise Marks and Attendance")
plt.xlabel("Student")
plt.ylabel("Score / Attendance (%)")
plt.legend()
plt.tight_layout()
plt.show()

# 2. Bar Plot: average Maths and Python scores by city
city_averages = data.groupby("City")[["Maths", "Python"]].mean()
city_averages.plot(kind="bar", figsize=(8, 5))
plt.title("Average Maths and Python Scores by City")
plt.xlabel("City")
plt.ylabel("Average Score")
plt.xticks(rotation=0)
plt.legend(title="Subject")
plt.tight_layout()
plt.show()

# 3. Scatter Plot: relationship between Maths and Python scores
plt.figure(figsize=(8, 5))
sns.scatterplot(data=data, x="Maths", y="Python", hue="City", s=100)
plt.title("Maths vs Python Scores")
plt.xlabel("Maths Score")
plt.ylabel("Python Score")
plt.tight_layout()
plt.show()

# 4. Heatmap: correlation between numerical columns
numeric_data = data.select_dtypes(include="number")
correlation_matrix = numeric_data.corr()

plt.figure(figsize=(7, 5))
sns.heatmap(correlation_matrix, annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5)
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()
