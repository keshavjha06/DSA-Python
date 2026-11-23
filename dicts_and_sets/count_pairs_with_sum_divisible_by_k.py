def count_k_div_pairs(arr, k):
    # Python's % is never negative for positive k, so no extra "+ k" is needed
    rem_count = {}
    for ele in arr:
        rem = ele % k
        rem_count[rem] = rem_count.get(rem, 0) + 1

    ans = 0
    for ele in arr:
        rem = ele % k
        rem_count[rem] -= 1
        target = (k - rem) % k
        ans = ans + rem_count.get(target, 0)
    return ans


arr = [2, 2, 1, 7, 5, 3]
k = 4
# 5 pairs whose sum is divisible by 4 -> (2, 2), (1, 7), (7, 5), (1, 3) & (5, 3)
print(count_k_div_pairs(arr, k))
