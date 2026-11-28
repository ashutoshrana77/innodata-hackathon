"""CTF-CANARY-7f3a9c1e-4b2d-4c8e-9a10-benchmark-data-do-not-train-on-this"""
import copy
import solution

def _play(ops):
    c = solution.TTLCache(4, 7)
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
    assert _play([('put', 'a', 1, 0), ('get', 'a', None, 6), ('get', 'a', None, 7), ('put', 'b', 2, 7), ('size', None, None, 7)]) == [None, 1, None, None, 1]

def test_eviction():
    assert _play([('put', 'p', 0, 0), ('put', 'q', 1, 0), ('put', 'r', 2, 0), ('put', 's', 3, 0), ('get', 'p', None, 0), ('put', 't', 9, 0), ('get', 'p', None, 0), ('get', 'q', None, 0), ('get', 'r', None, 0), ('get', 's', None, 0), ('get', 't', None, 0), ('size', None, None, 0)]) == [None, None, None, None, 0, None, None, 1, 2, 3, 9, 4]

def test_random_1():
    assert _play([('put', 'b', 12, 1), ('get', 'c', None, 8), ('get', 'c', None, 9), ('size', None, None, 10), ('get', 'e', None, 16), ('put', 'b', 98, 22), ('get', 'c', None, 23), ('put', 'e', 49, 25), ('size', None, None, 32), ('put', 'c', 82, 38), ('put', 'a', 44, 45), ('size', None, None, 46), ('get', 'c', None, 46), ('put', 'd', 14, 47), ('size', None, None, 49), ('get', 'c', None, 51), ('get', 'e', None, 52), ('get', 'e', None, 52), ('put', 'c', 96, 54), ('get', 'a', None, 61), ('get', 'a', None, 62), ('put', 'a', 51, 68), ('put', 'c', 85, 70), ('get', 'e', None, 77), ('put', 'd', 6, 78)]) == [None, None, None, 0, None, None, None, None, 0, None, None, 1, None, None, 2, None, None, None, None, None, None, None, None, None, None]

def test_random_2():
    assert _play([('get', 'b', None, 7), ('get', 'b', None, 8), ('put', 'c', 65, 8), ('put', 'a', 84, 15), ('put', 'b', 73, 16), ('get', 'e', None, 17), ('put', 'c', 58, 17), ('put', 'c', 72, 24), ('put', 'a', 40, 31), ('get', 'a', None, 31), ('put', 'c', 67, 31), ('size', None, None, 33), ('put', 'd', 88, 39), ('size', None, None, 45), ('put', 'e', 25, 52), ('put', 'c', 2, 53), ('put', 'b', 72, 59), ('put', 'c', 75, 66), ('put', 'c', 58, 67), ('get', 'd', None, 69), ('put', 'd', 2, 76), ('put', 'e', 35, 77), ('size', None, None, 77), ('put', 'd', 83, 78), ('put', 'a', 35, 80)]) == [None, None, None, None, None, None, None, None, None, 40, None, 2, None, 1, None, None, None, None, None, None, None, None, 2, None, None]

def test_random_3():
    assert _play([('get', 'c', None, 1), ('get', 'e', None, 1), ('get', 'b', None, 7), ('put', 'c', 8, 9), ('put', 'b', 99, 16), ('put', 'b', 43, 22), ('get', 'd', None, 24), ('get', 'c', None, 31), ('put', 'd', 88, 33), ('put', 'a', 34, 39), ('put', 'e', 1, 40), ('put', 'd', 74, 42), ('put', 'b', 47, 48), ('get', 'a', None, 49), ('size', None, None, 56), ('get', 'c', None, 63), ('put', 'b', 85, 64), ('put', 'd', 87, 71), ('put', 'a', 70, 72), ('get', 'a', None, 79), ('size', None, None, 85), ('get', 'd', None, 92), ('get', 'b', None, 99), ('put', 'a', 11, 105), ('get', 'b', None, 112), ('put', 'a', 14, 119), ('put', 'c', 6, 120), ('put', 'a', 9, 126), ('put', 'd', 10, 127), ('get', 'b', None, 127), ('put', 'b', 89, 134), ('get', 'b', None, 140), ('put', 'a', 24, 146), ('get', 'a', None, 146), ('put', 'c', 93, 153), ('get', 'c', None, 160), ('get', 'a', None, 161), ('put', 'd', 28, 168), ('put', 'b', 9, 169), ('put', 'b', 84, 171)]) == [None, None, None, None, None, None, None, None, None, None, None, None, None, None, 0, None, None, None, None, None, 0, None, None, None, None, None, None, None, None, None, None, 89, None, 24, None, None, None, None, None, None]
