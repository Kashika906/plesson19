student_data = {
    "id1": {"name": "Aman", "class": 9, "subject_integration": "Maths"},
    "id2": {"name": "Riya", "class": 9, "subject_integration": "Science"},
    "id3": {"name": "Aman", "class": 9, "subject_integration": "Maths"},
    "id4": {"name": "Karan", "class": 10, "subject_integration": "English"},
    "id5": {"name": "Priya", "class": 10, "subject_integration": "Hindi"}
}

result = {}
seen_keys = []

for student_id, details in student_data.items():
    unique_key = (details["name"], details["class"], details["subject_integration"])

    if unique_key not in seen_keys:
        seen_keys.append(unique_key)
        result[student_id] = details

for student_id, details in result.items():
    print(student_id, details)