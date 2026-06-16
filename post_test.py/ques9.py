import json
students = [
    {
    "name": "khyati",
    "age": 20,
    "city": "Bhopal",
    "course": "MBA",
    "marks": 95
    },
    {
    "name": "Manvi",
    "age": 21,
    "city": "mental assylum",
    "course": "psycology",
    "marks": 90
    },
    {
    "name": "gouri",
    "age": 20,
    "city": "karnataka",
    "course": "tourism",
    "marks": 99
    },
    {
    "name": "Ishita",
    "age": 20,
    "city": "sydney",
    "course": "Mtech",
    "marks": 98
    }
]
with open("students.json", "w") as file:
    json.dump(students, file, indent=4)
with open("students.json", "r") as file:
    data = json.load(file)
print("students with marks>70:")
for students in data:
    if students["marks"]>70:
        print(students)
print("Total students:", len(data))