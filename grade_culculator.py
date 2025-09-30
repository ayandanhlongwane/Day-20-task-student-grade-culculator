def calculate_average(grades):
    if len(grades) == 0:
        return 0
    total = 0
    for g in grades:
        total = total + g
    average = total / len(grades)
    return average
def assign_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"
def student_report(name, grades):
    avg = calculate_average(grades)
    final_grade = assign_grade(avg)

    print("\n=== Report for " + name + " ===")
    print("Grades:", grades)
    print("Average Score:", avg)
    print("Final Grade:", final_grade)
student_report("Ayanda", [85, 90, 78, 92])
student_report("Dorothy", [70, 65, 72, 68])
student_report("Tinashe", [95, 88, 92, 91])
