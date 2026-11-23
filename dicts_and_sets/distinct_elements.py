def count_distinct(arr):
    seen = set()
    for ele in arr:
        seen.add(ele)
    return len(seen)


arr = [2, 2, 3, 2]
print(count_distinct(arr))
