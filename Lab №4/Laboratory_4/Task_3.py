squares = []
for x in range(101):
    if x % 2 == 0:
        squares.append(x ** 2)

squares_comp = [x ** 2 for x in range(101) if x % 2 == 0]

print("Результаты совпадают:", squares == squares_comp)