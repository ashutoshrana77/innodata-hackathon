import re

def rle_encode(s):
    out, i = [], 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        n = j - i
        out.append(str(n) + s[i] if n >= 5 else s[i] * n)
        i = j
    return ''.join(out)

def rle_decode(s):
    return ''.join(ch * (int(n) if n else 1) for n, ch in re.findall(r'(\d*)([A-Za-z])', s))
