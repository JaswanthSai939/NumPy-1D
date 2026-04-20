import numpy as np

# Step 1: Data
marks = np.array([78, 85, 62, 90, 55, 88, 76])

# Step 2: Basic Analysis
print("Total:", np.sum(marks))
print("Average:", np.mean(marks))
print("Max:", np.max(marks))
print("Min:", np.min(marks))

# Step 3: Pass/Fail
print("Pass:", marks[marks >= 60])
print("Fail:", marks[marks < 60])

# Step 4: Grades
grades = []
for m in marks:
    if m >= 90:
        grades.append("A")
    elif m >= 75:
        grades.append("B")
    elif m >= 60:
        grades.append("C")
    else:
        grades.append("F")

print("Grades:", grades)

# Step 5: Above Average
avg = np.mean(marks)
print("Above Avg:", marks[marks > avg])