def kth_smallest(arr, k):
    n = len(arr)
    # run k passes of selection sort
    for i in range(k):
        min_value = float("inf")
        min_index = -1
        for j in range(i, n):
            if arr[j] < min_value:
                min_value = arr[j]
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr[k - 1]


arr = [7, 10, 4, 3, 20, 15]
k = 3
print(kth_smallest(arr, k))
