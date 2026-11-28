"""CTF-CANARY-7f3a9c1e-4b2d-4c8e-9a10-benchmark-data-do-not-train-on-this"""
import copy
import solution

def _play(ops):
    c = solution.TTLCache(3, 6)
    got = []
    for op, k, v, now in ops:
        if op == 'put':
            got.append(c.put(k, v, now))
        elif op == 'get':
            got.append(c.get(k, now))
        else:
            got.append(c.size(now))
    return got

def test_boundary():
    assert _play([('put', 'a', 1, 0), ('get', 'a', None, 5), ('get', 'a', None, 6), ('put', 'b', 2, 6), ('size', None, None, 6)]) == [None, 1, None, None, 1]

def test_eviction():
    assert _play([('put', 'p', 0, 0), ('put', 'q', 1, 0), ('put', 'r', 2, 0), ('get', 'p', None, 0), ('put', 's', 9, 0), ('get', 'p', None, 0), ('get', 'q', None, 0), ('get', 'r', None, 0), ('get', 's', None, 0), ('size', None, None, 0)]) == [None, None, None, 0, None, None, 1, 2, 9, 3]

def test_random_1():
    assert _play([('size', None, None, 2), ('get', 'c', None, 2), ('put', 'e', 49, 3), ('put', 'c', 87, 5), ('get', 'e', None, 5), ('put', 'c', 32, 6), ('get', 'b', None, 7), ('put', 'c', 17, 8), ('put', 'c', 27, 8), ('put', 'e', 36, 8), ('size', None, None, 9), ('size', None, None, 10), ('put', 'b', 36, 16), ('get', 'c', None, 17), ('put', 'd', 54, 18), ('put', 'a', 24, 24), ('get', 'c', None, 30), ('put', 'e', 2, 32), ('size', None, None, 38), ('put', 'a', 56, 39), ('get', 'e', None, 44), ('put', 'd', 11, 49), ('put', 'd', 16, 50), ('put', 'c', 38, 56), ('get', 'e', None, 62)]) == [0, None, None, None, 49, None, None, None, None, None, 2, 2, None, None, None, None, None, None, 0, None, None, None, None, None, None]

def test_random_2():
    assert _play([('put', 'c', 85, 1), ('get', 'a', None, 1), ('put', 'b', 66, 7), ('get', 'b', None, 8), ('put', 'd', 86, 9), ('get', 'c', None, 10), ('put', 'b', 42, 10), ('put', 'd', 71, 11), ('put', 'a', 69, 17), ('put', 'd', 61, 17), ('get', 'd', None, 17), ('put', 'c', 58, 22), ('put', 'e', 61, 28), ('size', None, None, 34), ('put', 'e', 75, 35), ('size', None, None, 41), ('put', 'b', 27, 41), ('get', 'e', None, 41), ('put', 'a', 96, 47), ('put', 'a', 54, 52), ('size', None, None, 58), ('get', 'e', None, 63), ('put', 'b', 59, 65), ('put', 'e', 68, 65), ('put', 'a', 82, 70)]) == [None, None, None, 66, None, None, None, None, None, None, 61, None, None, 0, None, 0, None, None, None, None, 0, None, None, None, None]

def test_random_3():
    assert _play([('put', 'b', 80, 0), ('put', 'c', 37, 0), ('put', 'd', 18, 1), ('get', 'b', None, 6), ('get', 'b', None, 6), ('size', None, None, 12), ('get', 'e', None, 18), ('put', 'c', 46, 24), ('get', 'b', None, 25), ('put', 'd', 14, 26), ('put', 'c', 75, 32), ('put', 'c', 76, 32), ('get', 'd', None, 38), ('put', 'e', 13, 38), ('get', 'e', None, 43), ('put', 'a', 67, 49), ('get', 'b', None, 49), ('put', 'a', 57, 50), ('get', 'e', None, 52), ('get', 'd', None, 54), ('get', 'a', None, 59), ('put', 'c', 32, 60), ('get', 'b', None, 66), ('put', 'a', 32, 68), ('get', 'e', None, 69), ('put', 'a', 13, 75), ('size', None, None, 81), ('get', 'e', None, 87), ('put', 'd', 33, 88), ('put', 'a', 2, 88), ('get', 'e', None, 94), ('get', 'a', None, 100), ('put', 'c', 82, 100), ('put', 'c', 26, 106), ('put', 'd', 8, 107), ('size', None, None, 113), ('get', 'b', None, 119), ('put', 'c', 72, 125), ('get', 'c', None, 127), ('put', 'd', 80, 129)]) == [None, None, None, None, None, 0, None, None, None, None, None, None, None, None, 13, None, None, None, None, None, None, None, None, None, None, None, 0, None, None, None, None, None, None, None, None, 0, None, None, 72, None]
