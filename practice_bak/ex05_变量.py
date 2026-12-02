students = [
    {"name": "小林", "score": 88},
    {"name": "小周", "score": 95},
    {"name": "小陈", "score": 72},
]
sorted_items = sorted(students,key = lambda x:x["score"],reverse = True)

for student in sorted_items:
    print(f"{student['name']}:{student['score']}")
