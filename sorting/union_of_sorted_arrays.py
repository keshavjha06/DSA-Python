def union_of_elements(a, b):
    ans = []
    i = 0
    j = 0
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            ans.append(a[i])
            i += 1
            j += 1
        elif a[i] < b[j]:
            ans.append(a[i])
            i += 1
        else:
            ans.append(b[j])
            j += 1

    # add whatever is left
    while i < len(a):
        ans.append(a[i])
        i += 1
    while j < len(b):
        ans.append(b[j])
        j += 1
    return ans


def union_without_duplicates(a, b):
    ans = []
    i = 0
    j = 0
    while i < len(a) or j < len(b):
        if i < len(a) and (j == len(b) or a[i] < b[j]):
            val = a[i]
            i += 1
        elif j < len(b) and (i == len(a) or b[j] < a[i]):
            val = b[j]
            j += 1
        else:  # a[i] == b[j]
            val = a[i]
            i += 1
            j += 1

        # skip values already added (handles repeats inside one array)
        if len(ans) == 0 or ans[-1] != val:
            ans.append(val)
    return ans


a = [1, 2, 3, 4, 5]
b = [1, 2, 3, 6, 7]
print(union_of_elements(a, b))
print(union_without_duplicates(a, b))
