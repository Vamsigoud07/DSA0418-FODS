import numpy as np

# Create 4x4 matrix
student_scores = np.array([
    [80, 75, 90, 85],
    [70, 85, 88, 92],
    [95, 78, 91, 89],
    [88, 82, 87, 84]
])

# Calculate average of each subject (column-wise)
avg = np.mean(student_scores, axis=0)

# Find index of highest average
max_index = np.argmax(avg)

subjects = ["Math", "Science", "English", "History"]

print("Average of each subject:", avg)
print("Highest average subject:", subjects[max_index])
