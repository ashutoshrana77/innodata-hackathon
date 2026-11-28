"""CTF-CANARY-7f3a9c1e-4b2d-4c8e-9a10-benchmark-data-do-not-train-on-this"""
import copy
import solution

def test_case_0():
    assert solution.coalesce_ranges(*copy.deepcopy(([],))) == []

def test_case_1():
    assert solution.coalesce_ranges(*copy.deepcopy(([(20, 20)],))) == [(20, 20, 1)]

def test_case_2():
    assert solution.coalesce_ranges(*copy.deepcopy(([(24, 26), (2, 5)],))) == [(2, 5, 1), (24, 26, 1)]

def test_case_3():
    assert solution.coalesce_ranges(*copy.deepcopy(([(4, 7), (9, 14), (11, 13)],))) == [(4, 14, 3)]

def test_case_4():
    assert solution.coalesce_ranges(*copy.deepcopy(([(18, 18), (21, 24), (5, 9), (27, 33), (10, 16), (3, 4), (2, 3)],))) == [(2, 33, 7)]

def test_case_5():
    assert solution.coalesce_ranges(*copy.deepcopy(([(2, 2), (15, 16), (18, 20), (11, 17), (18, 20), (17, 22), (20, 26), (19, 22), (19, 19)],))) == [(2, 2, 1), (11, 26, 8)]

def test_case_6():
    assert solution.coalesce_ranges(*copy.deepcopy(([(29, 35), (8, 8), (20, 25), (29, 35), (8, 10), (0, 1), (14, 16), (19, 24), (6, 12)],))) == [(0, 1, 1), (6, 35, 8)]

def test_case_7():
    assert solution.coalesce_ranges(*copy.deepcopy(([(16, 19), (24, 28), (18, 22), (13, 16)],))) == [(13, 28, 4)]

def test_case_8():
    assert solution.coalesce_ranges(*copy.deepcopy(([(24, 25), (12, 18), (8, 11), (23, 27)],))) == [(8, 18, 2), (23, 27, 2)]
