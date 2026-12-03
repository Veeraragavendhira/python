students = [
    ("Arun", 80),
    ("Bala", 65),
    ("Kumar", 90),
    ("Ajay", 75)
]
result = sorted(students, key=lambda x: x[1])
print(result)

