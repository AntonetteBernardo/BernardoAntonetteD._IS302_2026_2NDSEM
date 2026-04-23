def calculate_average(grade1_adb, grade2_adb, grade3_adb):
    """Calculate the average of three grades"""
    return (grade1_adb + grade2_adb + grade3_adb) / 3

def get_remark(average_adb):
    """Return the remark based on the average grade"""
    if average_adb >= 90:
        return "Excellent"
    elif average_adb >= 85:
        return "Very Good"
    elif average_adb >= 80:
        return "Good"
    elif average_adb >= 75:
        return "Fair"
    else:
        return "Failed"

# Main program
print("----- STUDENT GRADE PROCESSOR -----")
student_name_adb = input("Enter student name: ")
grade1_adb = float(input("Enter first grade: "))
grade2_adb = float(input("Enter second grade: "))
grade3_adb = float(input("Enter third grade: "))

# Calculate average and get remark
average_adb = calculate_average(grade1_adb, grade2_adb, grade3_adb)
remark_adb = get_remark(average_adb)

# Display results
print("\n----- RESULTS -----")
print("Student Name:", student_name_adb)
print("Grade 1:", grade1_adb)
print("Grade 2:", grade2_adb)
print("Grade 3:", grade3_adb)
print("Average:", round(average_adb, 2))
print("Remark:", remark_adb)
