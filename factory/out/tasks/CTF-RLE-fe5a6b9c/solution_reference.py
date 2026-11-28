import re

def rle_encode(s):
    out, i = [], 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        n = j - i
        out.append(s[i] + str(n) if n >= 5 else s[i] * n)
        i = j
    return ''.join(out)
