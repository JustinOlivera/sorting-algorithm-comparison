# Project No.: 6
# Author: Justo Olivera
# Description:
# Compares recursive Bubble, Insertion, and Quick sort algorithms
# by timing them on increasing list sizes and graphing the results.

import random
import time
import sys
import matplotlib.pyplot as plt

sys.setrecursionlimit(20000)

# ---------------- SORTING ALGORITHMS ---------------- #

def bubble_sort_recursive(arr, n=None):
    if n is None:
        n = len(arr)
    if n <= 1:
        return arr

    for i in range(n - 1):
        if arr[i] > arr[i + 1]:
            arr[i], arr[i + 1] = arr[i + 1], arr[i]

    return bubble_sort_recursive(arr, n - 1)


def insertion_sort_recursive(arr, n=None):
    if n is None:
        n = len(arr)
    if n <= 1:
        return arr

    insertion_sort_recursive(arr, n - 1)

    last = arr[n - 1]
    j = n - 2

    while j >= 0 and arr[j] > last:
        arr[j + 1] = arr[j]
        j -= 1

    arr[j + 1] = last
    return arr


def quick_sort_recursive(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    mid = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort_recursive(left) + mid + quick_sort_recursive(right)

# ---------------- TESTING & TIMING ---------------- #

sizes = [10, 50, 100, 500, 1000, 3000]
times = {"bubble": [], "insertion": [], "quick": []}

print("\n--- Sorting Algorithm Time Comparison ---\n")

for n in sizes:
    print(f"List size = {n}")
    base = [random.randint(1, n) for _ in range(n)]

    arr = base.copy()
    start = time.perf_counter()
    bubble_sort_recursive(arr)
    end = time.perf_counter()
    times["bubble"].append(end - start)
    print(f"  Bubble Sort:    {end - start:.6f} seconds")

    arr = base.copy()
    start = time.perf_counter()
    insertion_sort_recursive(arr)
    end = time.perf_counter()
    times["insertion"].append(end - start)
    print(f"  Insertion Sort: {end - start:.6f} seconds")

    arr = base.copy()
    start = time.perf_counter()
    quick_sort_recursive(arr)
    end = time.perf_counter()
    times["quick"].append(end - start)
    print(f"  Quick Sort:     {end - start:.6f} seconds")

    print()

# ---------------- GRAPHING ---------------- #

plt.figure()
plt.plot(sizes, times["bubble"], "o-", label="Bubble Sort")
plt.plot(sizes, times["insertion"], "s-", label="Insertion Sort")
plt.plot(sizes, times["quick"], "^-", label="Quick Sort")

plt.xlabel("List Size")
plt.ylabel("Time (seconds)")
plt.title("Sorting Algorithm Performance (Recursive)")
plt.legend()
plt.grid(True)

plt.savefig("sort_performance.png")
plt.show()
