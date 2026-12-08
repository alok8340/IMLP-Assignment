import numpy as np
import pandas as pd

# Create a dataset
data = {
    'Marks': [50, 60, 70, 80, 90, 100]
}

df = pd.DataFrame(data)

# Select numerical column
marks = df['Marks']

# Calculate statistics
mean = np.mean(marks)
median = np.median(marks)
std_dev = np.std(marks)
variance = np.var(marks)

# Calculate quartiles
q1 = np.percentile(marks, 25)
q2 = np.percentile(marks, 50)
q3 = np.percentile(marks, 75)

# Display results
print("Mean:", mean)
print("Median:", median)
print("Standard Deviation:", std_dev)
print("Variance:", variance)
print("Q1:", q1)
print("Q2:", q2)
print("Q3:", q3)

print("\nDepartment-wise Average Salary:")
print(group['Salary'].mean())

# Calculate total salary

print("\nDepartment-wise Total Salary:")
print(group['Salary'].sum())

# Count employees in each department

print("\nDepartment-wise Employee Count:")
print(group['Salary'].count())