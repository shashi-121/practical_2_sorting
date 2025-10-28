import random
import time
import matplotlib.pyplot as plt

def quick_sort(arr, low, high):
    if low < high:
        p = partition(arr, low, high)
        quick_sort(arr, low, p - 1)
        quick_sort(arr, p + 1, high)

def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

# generate random array
def generate_random_array(n):
    return [random.randint(0, 10000) for _ in range(n)]

if __name__ == "__main__":
    sizes = [10, 50, 100, 500, 1000, 3000, 5000, 6000, 7000, 8000]
    times = []

    for n in sizes:
        arr = generate_random_array(n)

        start = time.time()
        quick_sort(arr,0,n-1)   # sort the array
        end = time.time()

        time_taken = end - start
        times.append(time_taken)

        print(f"Sorted {n} elements in {time_taken:.6f} seconds")

    # Plot results
    plt.plot(sizes, times, marker="o")
    plt.xlabel("Array Size (n)")
    plt.ylabel("Time (seconds)")
    plt.title("Quick Sort (Python's sort) Performance")
    plt.grid(True)
    plt.show()
