total_days=int(input( "Enter Total Number of Working Days:"))
absent_days=int(input("Enter Total Number Of Days Absent:"))

# Calculate attended days
attended_days = total_days - absent_days

# Calculate percentage
percentage = (attended_days / total_days) * 100

# Display percentage
print("Attendance Percentage:", percentage)

# Check eligibility
if percentage < 75:
    print("Student is NOT eligible to sit in the exam.")
else:
    print("Student is eligible to sit in the exam.")