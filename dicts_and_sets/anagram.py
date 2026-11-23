def is_anagram(s1, s2):
    if len(s1) != len(s2):
        return False
    freq_map = {}
    for ch in s1:
        freq_map[ch] = freq_map.get(ch, 0) + 1
    for ch in s2:
        if ch not in freq_map:
            return False
        if freq_map[ch] == 0:
            return False
        freq_map[ch] -= 1
    return True


s1 = "listen"
s2 = "silent"
print(is_anagram(s1, s2))
