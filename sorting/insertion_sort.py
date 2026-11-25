def insertion_sort(arr):
    for i in range(1, len(arr)):
        j = i
        while j > 0 and arr[j] < arr[j - 1]:
            arr[j], arr[j - 1] = arr[j - 1], arr[j]
            j -= 1


arr = [3, 1, 0, 11, 9, 2]
insertion_sort(arr)
for ele in arr:
    print(ele, end=" ")
print()
