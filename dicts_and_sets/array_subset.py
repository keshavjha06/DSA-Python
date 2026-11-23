def is_subset(a, b):
    freq_map = {}
    for ele in a:
        if ele in freq_map:
            freq_map[ele] += 1
        else:
            freq_map[ele] = 1

    for ele in b:
        if ele not in freq_map:
            return False
        if freq_map[ele] == 0:
            return False
        freq_map[ele] -= 1
    return True


a = [11, 1, 13, 21, 3, 7, 3]
b = [11, 3, 7, 1]
print(is_subset(a, b))
