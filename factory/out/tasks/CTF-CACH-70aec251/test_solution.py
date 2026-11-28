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
    assert _play([('put', 'p', 0, 0), ('put', 'q', 1, 0), ('put', 'r', 2, 0), ('get', 'p', None, 0), ('put', 's', 9, 0), ('get', 'p', None, 0), ('get', 'q', None, 0), ('get', 'r', None, 0), ('get', 's', None, 0), ('size', None, None, 0)]) == [None, None, None, 0, None, 0, None, 2, 9, 3]

def test_random_1():
    assert _play([('get', 'b', None, 6), ('put', 'a', 30, 11), ('get', 'a', None, 13), ('get', 'a', None, 18), ('put', 'a', 26, 18), ('put', 'b', 45, 23), ('size', None, None, 24), ('get', 'e', None, 25), ('get', 'd', None, 31), ('get', 'c', None, 33), ('put', 'e', 5, 39), ('put', 'b', 98, 39), ('put', 'e', 39, 45), ('put', 'a', 7, 51), ('get', 'a', None, 52), ('get', 'd', None, 58), ('put', 'c', 10, 63), ('get', 'd', None, 69), ('size', None, None, 75), ('put', 'b', 33, 81), ('get', 'd', None, 86), ('get', 'e', None, 86), ('get', 'd', None, 92), ('get', 'b', None, 98), ('get', 'b', None, 99)]) == [None, None, 30, None, None, None, 1, None, None, None, None, None, None, None, 7, None, None, None, 0, None, None, None, None, None, None]

def test_random_2():
    assert _play([('put', 'a', 50, 1), ('size', None, None, 7), ('put', 'c', 93, 12), ('put', 'a', 27, 18), ('put', 'a', 20, 20), ('put', 'e', 17, 20), ('put', 'b', 28, 21), ('get', 'a', None, 21), ('put', 'd', 21, 27), ('get', 'e', None, 28), ('put', 'c', 75, 34), ('get', 'e', None, 35), ('put', 'd', 76, 41), ('get', 'b', None, 42), ('size', None, None, 43), ('put', 'e', 74, 45), ('put', 'c', 43, 46), ('size', None, None, 52), ('put', 'e', 79, 53), ('put', 'a', 67, 59), ('get', 'e', None, 60), ('get', 'c', None, 65), ('put', 'd', 35, 65), ('put', 'c', 17, 70), ('get', 'c', None, 71)]) == [None, 0, None, None, None, None, None, 20, None, None, None, None, None, None, 1, None, None, 0, None, None, None, None, None, None, 17]

def test_random_3():
    assert _play([('put', 'e', 41, 1), ('put', 'c', 94, 7), ('put', 'e', 98, 12), ('put', 'c', 71, 18), ('put', 'e', 88, 23), ('get', 'c', None, 28), ('get', 'e', None, 33), ('get', 'c', None, 34), ('put', 'b', 59, 35), ('put', 'e', 22, 35), ('put', 'a', 40, 41), ('size', None, None, 47), ('put', 'a', 4, 48), ('put', 'b', 55, 48), ('put', 'a', 33, 50), ('size', None, None, 55), ('get', 'b', None, 56), ('put', 'd', 29, 58), ('put', 'b', 59, 64), ('put', 'e', 13, 66), ('put', 'a', 40, 67), ('get', 'a', None, 73), ('size', None, None, 79), ('put', 'e', 66, 79), ('get', 'd', None, 80), ('put', 'a', 68, 82), ('get', 'a', None, 82), ('put', 'c', 21, 83), ('get', 'a', None, 83), ('get', 'c', None, 89), ('put', 'e', 36, 94), ('put', 'c', 38, 95), ('put', 'd', 69, 101), ('get', 'b', None, 102), ('put', 'b', 56, 108), ('get', 'b', None, 110), ('put', 'c', 99, 111), ('get', 'c', None, 116), ('put', 'a', 97, 117), ('put', 'a', 20, 123)]) == [None, None, None, None, None, None, None, None, None, None, None, 0, None, None, None, 1, None, None, None, None, None, None, 0, None, None, None, 68, None, 68, None, None, None, None, None, None, 56, None, 99, None, None]
