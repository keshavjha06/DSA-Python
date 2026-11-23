def find_two_sum(arr, target):
    seen = set()
    for ele in arr:
        rem = target - ele  # ele + rem = target
        if rem in seen:
            return True
        seen.add(ele)
    return False


arr = [1, 3, -1, 8, 4, 2]
target = 5
print(find_two_sum(arr, target))
