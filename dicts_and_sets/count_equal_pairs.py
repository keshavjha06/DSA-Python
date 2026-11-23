def equal_pairs(s):
    freq_map = {}
    for ch in s:
        freq_map[ch] = freq_map.get(ch, 0) + 1
    pairs = 0
    for ch in freq_map:
        freq = freq_map[ch]
        pairs = pairs + freq * freq
    return pairs


s = "ananya"  # a * 3 + n * 2 + y * 1 = 9 + 4 + 1 = 14
print(equal_pairs(s))
