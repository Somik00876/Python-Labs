import time

sizes = [10_000, 100_000, 1_000_000]
runs = 7

for size in sizes:
    data = list(range(size))
    times = []
    times_comp = []
    
    for _ in range(runs):
        start = time.time()
        res = []
        for x in data:
            if x % 2 == 0:
                res.append(x ** 2)
        times.append(time.time() - start)
   
    for _ in range(runs):
        start = time.time()
        res = [x ** 2 for x in data if x % 2 == 0]
        times_comp.append(time.time() - start)
        
    avg = sum(times) / runs
    avg_comp = sum(times_comp) / runs
    
    print(f"=== Размер списка: {size} элементов ===")
    print("Цикл (сек):", [round(t, 5) for t in times], f"| Среднее: {avg:.5f} с")
    print("Comp (сек):", [round(t, 5) for t in times_comp], f"| Среднее: {avg_comp:.5f} с\n")
