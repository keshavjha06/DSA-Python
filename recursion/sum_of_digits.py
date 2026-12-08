def sum_of_array(arr, n):
    # sum of arr[0..n]
    if n == 0:
        return arr[0]
    return arr[n] + sum_of_array(arr, n - 1)


arr = [12, 2, 30, 13, 5]
print(sum_of_array(arr, len(arr) - 1))
