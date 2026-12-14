print("=" * 50)
print("Student Grade Management".center(50))
print("=" * 50)

students = []
names = []
rolls = []
marks_list = []

n = int(input("Enter total no. of students: "))

for i in range(n):
    print(f"\nEnter student {i + 1} Detail:")
    name = input("Enter name: ").strip().title()
    roll = input("Enter roll: ").strip()
    m1 = float(input("Enter marks of sub1: "))
    m2 = float(input("Enter marks of sub2: "))
    m3 = float(input("Enter marks of sub3: "))
    m4 = float(input("Enter marks of sub4: "))
    m5 = float(input("Enter marks of sub5: "))

    mark = [m1, m2, m3, m4, m5]

    names.append(name)
    rolls.append(roll)
    marks_list.append(mark)

    total = sum(mark)
    percentage = (total / 500) * 100

    if percentage > 90:
        grade = "A+"
    elif percentage > 80:
        grade = "A"
    elif percentage > 70:
        grade = "B"
    elif percentage > 60:
        grade = "C"
    elif percentage > 50:
        grade = "D"
    elif percentage > 40:
        grade = "E"
    else:
        grade = "F"

    status = "Pass" if percentage > 40 else "Fail"

    student_details = {
        "Name": name,
        "Roll": roll,
        "Marks": mark,
        "Total": total,
        "Percentage": percentage,
        "Grade": grade,
        "Status": status,
    }

    students.append(student_details)

print("\n" + "==" * 25)
print("Grade Report".center(50))
print("==" * 25)

for student in students:
    print("\nName       :", student["Name"])
    print("Roll No    :", student["Roll"])
    print("Marks      :", student["Marks"])
    print(f"Total      : {student['Total']} | Percentage : {student['Percentage']:.2f}%")
    print(f"Grade      : {student['Grade']} | Status     : {student['Status']}")
    print("-" * 50)

if students:
    print("\n" + "==" * 25)
    print("Class Statistics".center(50))
    print("==" * 25)

    total_pass = 0
    total_fail = 0
    percentages = []

    for student in students:
        if student["Status"] == "Pass":
            total_pass += 1
        else:
            total_fail += 1
        percentages.append(student["Percentage"])

    class_avg = sum(percentages) / len(percentages)
    high_percentage = max(percentages)
    lowest_percentage = min(percentages)

    print("\nTotal Students  :", len(percentages))
    print("Passed          :", total_pass)
    print("Failed          :", total_fail)
    print(f"Class Average   : {class_avg:.2f}%")
    print(f"Class Highest % : {high_percentage:.2f}%")
    print(f"Class Lowest %  : {lowest_percentage:.2f}%")

    print("\n" + "=" * 80)
    print("TOP PERFORMERS".center(80))
    print("=" * 80)

    top_students = students.copy()

    # Manual sorting in descending order
    for i in range(len(top_students)):
        for j in range(len(top_students) - 1):
            if top_students[j]["Percentage"] < top_students[j + 1]["Percentage"]:
                top_students[j], top_students[j + 1] = top_students[j + 1], top_students[j]

    for idx, student in enumerate(top_students, start=1):
        print(f"{idx}. {student['Name']} - {student['Percentage']:.2f}%")

    print("\n" + "=" * 80)
    print("SUBJECT WISE ANALYSIS".center(80))
    print("=" * 80)

    for sub_idx in range(5):
        total_marks = sum(s["Marks"][sub_idx] for s in students)
        average = total_marks / len(students)
        print(f"Subject {sub_idx + 1}: Average = {average:.2f}")
else:
    print("\nNo student records available for statistics or analysis.")

print("=" * 80)

search = input("\nSearch for a student? (y/n): ").strip().lower()

if search == "y":
    search_value = input("Enter name or roll number: ").strip()
    found = False

    for s in students:
        if s["Name"].lower() == search_value.lower() or s["Roll"] == search_value:
            print("\nFound!")
            print("Name:", s["Name"])
            print("Roll:", s["Roll"])
            print(f"Percentage: {s['Percentage']:.2f}%")
            print("Grade:", s["Grade"])
            print("Status:", s["Status"])
            found = True
            break

    if not found:
        print("Student not found!")

print("\n" + "=" * 80)
print("Thank you for using the system!".center(80))
print("=" * 80)