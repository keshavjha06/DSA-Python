def selection_sort_descending(arr):
    n = len(arr)
    for i in range(n - 1):
        max_value = float("-inf")
        max_index = -1
        for j in range(i, n):
            if arr[j] > max_value:
                max_value = arr[j]
                max_index = j
        arr[i], arr[max_index] = arr[max_index], arr[i]


arr = [4, 1, 0, -1, 11, 9, 10]
selection_sort_descending(arr)
print(arr)
