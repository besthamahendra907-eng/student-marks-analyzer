import numpy as np

names = np.array(["Asha", "Ravi", "Kiran", "Meena", "John"])
# columns: Maths, Python, DBMS
marks = np.array([
    [85, 92, 78],
    [70, 88, 65],
    [95, 91, 89],
    [60, 75, 80],
    [82, 68, 74],
])

totals = marks.sum(axis=1)

for name, total in zip(names, totals):
    print(name, "total:", total, "average:", round(total / 3, 2))

print("Subject averages:", marks.mean(axis=0))
print("Topper:", names[totals.argmax()])
