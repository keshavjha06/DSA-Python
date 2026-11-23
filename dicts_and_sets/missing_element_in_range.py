def missing_range(arr, low, high):
    present = set()
    for ele in arr:
        present.add(ele)
    result = []
    for i in range(low, high + 1):
        if i not in present:
            result.append(i)
    return result


arr = [1, 4, 5, 7, 10]
low = 1
high = 10
print(missing_range(arr, low, high))
