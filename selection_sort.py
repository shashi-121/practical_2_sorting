import time
import random
import matplotlib.pyplot as plt
 
 
def selection_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j

        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]


if __name__ == "__main__":
    sizes = sizes = [10,50,100,500,1000,3000,5000,6000,7000,8000] 
    times = []

    for n in sizes:
        arr = [random.randint(0, 10000) for _ in range(n)]
        
        start = time.time()
        selection_sort(arr)
        end = time.time()
        
        t = end - start
        times.append(t)
        print(f"Sorted {n} elements in {t:.6f} seconds")


    plt.plot(sizes, times, marker='o')
    plt.title("Selection Sort: Array Size vs Time")
    plt.xlabel("Array Size (n)")
    plt.ylabel("Time (seconds)")
    plt.grid(True)
    plt.show()
