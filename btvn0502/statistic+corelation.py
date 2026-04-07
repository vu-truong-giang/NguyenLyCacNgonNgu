import math
import os
import sys
FILE_DIR  = os.path.abspath(os.path.dirname(__file__))
sys.path.append(os.path.dirname(FILE_DIR))

def read_data(file_path):
    xs, ys = [], []

    with open(os.path.join(FILE_DIR, file_path)) as f:
        next(f)  # bỏ header

        for line in f:
            parts = line.strip().split()

            if len(parts) < 2:
                continue

            xs.append(float(parts[0]))  # x1
            ys.append(float(parts[1]))  # y1

    return xs, ys
    
    
    xs, ys = [], []

    with open(file_path) as f:
        next(f)  # bỏ header

        for line in f:
            parts = line.strip().split()

            if len(parts) < 2:
                continue

            xs.append(float(parts[0]))  # x1
            ys.append(float(parts[1]))  # y1

    return xs, ys
def mean(arr):
    return sum(arr) / len(arr)


def variance(arr):
    m = mean(arr)
    return sum((x - m) ** 2 for x in arr) / len(arr)


def correlation(x, y):
    mx, my = mean(x), mean(y)
    num = sum((xi - mx) * (yi - my) for xi, yi in zip(x, y))
    den = math.sqrt(
        sum((xi - mx) ** 2 for xi in x) *
        sum((yi - my) ** 2 for yi in y)
    )
    return num / den


# main
xs, ys = read_data("Anscombe.txt")
print("Data size:", len(xs))
print(xs[:5], ys[:5])
mid = len(xs) // 2

x1, y1 = xs[:mid], ys[:mid]
x2, y2 = xs[mid:], ys[mid:]

print("Half 1 corr:", correlation(x1, y1))
print("Half 2 corr:", correlation(x2, y2))

