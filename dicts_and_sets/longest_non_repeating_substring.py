# Longest substring without repeating characters (sliding window)
def longest_unique_substring(s):
    i = 0
    j = 0
    freq_map = {}
    ans = 0
    while j < len(s):
        ch = s[j]
        freq_map[ch] = freq_map.get(ch, 0) + 1
        # shrink the window until ch appears only once
        while freq_map[ch] > 1:
            ch2 = s[i]
            freq_map[ch2] -= 1
            i += 1
        ans = max(ans, j - i + 1)
        j += 1
    return ans


s = "geeksforgeeks"  # eksforg - 7
print(longest_unique_substring(s))
