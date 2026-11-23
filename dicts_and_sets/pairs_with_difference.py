def count_pairs_brute_force(arr, k):
    pairs = set()
    n = len(arr)
    for i in range(n):
        for j in range(i + 1, n):
            if abs(arr[i] - arr[j]) == k:
                pairs.add((i, j))
    return len(pairs)


def count_pairs_hashmap(arr, k):
    freq_map = {}
    count = 0
    for ele in arr:
        # check both (ele - k) and (ele + k) to find all pairs with absolute difference k
        count += freq_map.get(ele - k, 0)
        count += freq_map.get(ele + k, 0)
        freq_map[ele] = freq_map.get(ele, 0) + 1
    return count


arr = [1, 4, 1, 4, 5]
k = 3
print(count_pairs_brute_force(arr, k))
print(count_pairs_hashmap(arr, k))
