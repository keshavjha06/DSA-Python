def most_frequent(s):
    freq_map = {}
    for ch in s:
        if ch in freq_map:
            freq_map[ch] += 1  # overwrite
        else:
            freq_map[ch] = 1

    max_freq = 0
    for ch in freq_map:
        if freq_map[ch] > max_freq:
            max_freq = freq_map[ch]

    # on a tie, pick the alphabetically smallest character
    ans = "z"
    for ch in freq_map:
        if freq_map[ch] == max_freq and ch < ans:
            ans = ch
    return ans


s = "testsample"
print(most_frequent(s))
