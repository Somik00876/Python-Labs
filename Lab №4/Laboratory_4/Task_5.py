students = [
    {"name": "Санек", "score": 85, "attempts": 2},
    {"name": "Виталик", "score": 42, "attempts": 1},
    {"name": "Скебоб", "score": 72, "attempts": 4},
    {"name": "Брдыщ", "score": 90, "attempts": 3},
    {"name": "Олег", "score": 60, "attempts": 3}
]

stud_true = []
for s in students:
    if s["score"] >= 60 and s["attempts"] <= 3:
        stud_true.append(s["name"])

stud_true_comp = [s["name"] for s in students if s["score"] >= 60 and s["attempts"] <= 3]

print("Обычный цикл:", stud_true)
print("List comprehension:", stud_true_comp)
print("Результаты совпадают:", stud_true == stud_true_comp)