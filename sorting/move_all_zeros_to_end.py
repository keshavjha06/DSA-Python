def move_all_zeros_to_end(arr):
    j = 0  # next position for a non-zero element
    for i in range(len(arr)):
        if arr[i] != 0:
            arr[i], arr[j] = arr[j], arr[i]
            j += 1


arr = [1, 0, -2, 3, 0, 4, 8, 0, 10, 12]
move_all_zeros_to_end(arr)
print(arr)
