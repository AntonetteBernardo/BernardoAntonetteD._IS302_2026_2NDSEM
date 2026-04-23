print("----- GRADE LIST ANALYZER -----")
grades_adb = []

# Ask user to enter 5 grades
for i_adb in range(1, 6):
    grade_adb = float(input(f"Enter grade {i_adb}: "))
    grades_adb.append(grade_adb)

# Compute statistics
average_grade_adb = sum(grades_adb) / len(grades_adb)
highest_grade_adb = max(grades_adb)
lowest_grade_adb = min(grades_adb)

# Display results
print("\n----- RESULTS -----")
print("Grades:", grades_adb)
print("Average Grade:", round(average_grade_adb, 1))
print("Highest Grade:", highest_grade_adb)
print("Lowest Grade:", lowest_grade_adb)
