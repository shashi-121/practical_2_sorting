import time
import random
import matplotlib.pyplot as plt
 
 
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key


if __name__ == "__main__":
    sizes = sizes = [10,50,100,500,1000,3000,5000,6000,7000,8000] 
    times = []

    for n in sizes:
        arr = [random.randint(0, 10000) for _ in range(n)]
        
        start = time.time()
        insertion_sort(arr)
        end = time.time()
        
        t = end - start
        times.append(t)
        print(f"Sorted {n} elements in {t:.6f} seconds")


    plt.plot(sizes, times, marker='o')
    plt.title("Insertion Sort: Array Size vs Time")
    plt.xlabel("Array Size (n)")
    plt.ylabel("Time (seconds)")
    plt.grid(True)
    plt.show()
