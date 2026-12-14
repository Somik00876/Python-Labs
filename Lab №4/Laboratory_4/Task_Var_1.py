names = ["Анна", "Борис", "Вера", "Глеб"]
grades = [5, 3, 4, 2]

print("Нумерованная ведомость:")
for num, (name, grade) in enumerate(zip(names, grades), start=1):
    print(f"{num}. {name} — {grade}")

good_students = [name for name, grade in zip(names, grades) if grade >= 4]
print("\nСтуденты с оценкой не ниже 4:", good_students)

gradebook = {name: grade for name, grade in zip(names, grades)}
print("Словарь успеваемости:", gradebook)