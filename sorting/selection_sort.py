# select the smallest element and place it at the beginning
def selection_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        min_value = float("inf")
        min_index = -1
        for j in range(i, n):
            if arr[j] < min_value:
                min_value = arr[j]
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]


arr = [3, 1, 0, 11, 9, 2]
selection_sort(arr)
print(arr)
