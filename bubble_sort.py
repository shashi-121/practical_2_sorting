import time
import random
import matplotlib.pyplot as plt
 
 
def bubble_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]


if __name__ == "__main__":
    sizes = sizes = [10,50,100,500,1000,3000,5000,6000,7000,8000] 
    times = []

    for n in sizes:
        arr = [random.randint(0, 10000) for _ in range(n)]
        
        start = time.time()
        bubble_sort(arr)
        end = time.time()
        
        t = end - start
        times.append(t)
        print(f"Sorted {n} elements in {t:.6f} seconds")


    plt.plot(sizes, times, marker='o')
    plt.title("Bubble Sort: Array Size vs Time")
    plt.xlabel("Array Size (n)")
    plt.ylabel("Time (seconds)")
    plt.grid(True)
    plt.show()
