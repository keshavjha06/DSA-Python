def two_sum(arr, target):
    arr.sort()
    i = 0
    j = len(arr) - 1
    while i < j:
        total = arr[i] + arr[j]
        if total == target:
            return True
        elif total > target:
            j -= 1
        else:
            i += 1
    return False


arr = [7, 11, 2, 5, 4, 6]
target = 7
print(two_sum(arr, target))
