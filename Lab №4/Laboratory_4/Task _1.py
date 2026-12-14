grades = [5, 4, 3, 2, 1]

print("--- Ручной счётчик ---")
index = 1
for grade in grades:
    print(f"{index}. Оценка: {grade}")
    index += 1

print("\n--- Функция enumerate() ---")
for index, grade in enumerate(grades, start=1):
    print(f"{index}. Оценка: {grade}")