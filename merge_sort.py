import random
import time
import matplotlib.pyplot as plt

def merge(arr, left, mid, right):
    n1 = mid - left + 1
    n2 = right - mid

    L = arr[left:mid+1]
    R = arr[mid+1:right+1]

    i = j = 0
    k = left

    while i < n1 and j < n2:
        if L[i] <= R[j]:
            arr[k] = L[i]
            i += 1
        else:
            arr[k] = R[j]
            j += 1
        k += 1

    while i < n1:
        arr[k] = L[i]
        i += 1
        k += 1

    while j < n2:
        arr[k] = R[j]
        j += 1
        k += 1


def merge_sort(arr, left, right):
    if left < right:
        mid = left + (right - left) // 2
        merge_sort(arr, left, mid)
        merge_sort(arr, mid + 1, right)
        merge(arr, left, mid, right)


def generate_random_array(n):
    return [random.randint(0, 10000) for _ in range(n)]


if __name__ == "__main__":
    sizes = [10,50,100,500,1000,3000,5000,6000,7000,8000]
    times = []

    for n in sizes:
        arr = generate_random_array(n)
        
        start = time.time()
        merge_sort(arr, 0, n - 1)
        end = time.time()

        time_taken = end - start
        times.append(time_taken)

        print(f"Sorted {n} elements in {time_taken:.6f} seconds")

    
    plt.plot(sizes, times, marker="o")
    plt.xlabel("Array Size (n)")
    plt.ylabel("Time (seconds)")
    plt.title("Merge Sort Performance")
    plt.grid(True)
    plt.show()
