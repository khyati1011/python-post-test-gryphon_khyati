students = {"gouri", "khyati", "mahi", "khyati", "ishita", "kanak", "manvi"}
print(students)
students.add("priya")
students.add("srishti")
marks_dict = {
    "khyati": 92,
    "gouri": 85,
    "mahi": 78,
    "ishita": 88,
}
for student, marks in marks_dict.items():
    if marks>=75:
        print(student,"-Distinction")
    elif marks>=60:
        print(student,"-pass")
    else:
      print(student,"-fail")