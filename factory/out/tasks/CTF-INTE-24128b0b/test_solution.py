"""CTF-CANARY-7f3a9c1e-4b2d-4c8e-9a10-benchmark-data-do-not-train-on-this"""
import copy
import solution

def test_case_0():
    assert solution.coalesce_ranges(*copy.deepcopy(([],))) == []

def test_case_1():
    assert solution.coalesce_ranges(*copy.deepcopy(([(11, 17)],))) == [(11, 17, 1)]

def test_case_2():
    assert solution.coalesce_ranges(*copy.deepcopy(([(10, 11), (27, 27)],))) == [(10, 11, 1), (27, 27, 1)]

def test_case_3():
    assert solution.coalesce_ranges(*copy.deepcopy(([(8, 11), (21, 24), (1, 5), (0, 6)],))) == [(0, 11, 3), (21, 24, 1)]

def test_case_4():
    assert solution.coalesce_ranges(*copy.deepcopy(([(19, 22), (12, 14), (18, 19), (6, 9)],))) == [(6, 22, 4)]

def test_case_5():
    assert solution.coalesce_ranges(*copy.deepcopy(([(14, 19), (19, 20), (17, 23), (9, 11), (21, 26), (21, 25), (4, 6), (30, 32), (21, 26)],))) == [(4, 32, 9)]

def test_case_6():
    assert solution.coalesce_ranges(*copy.deepcopy(([(1, 4), (11, 16), (5, 6), (1, 4), (1, 2), (17, 23), (9, 9), (25, 29)],))) == [(1, 29, 8)]

def test_case_7():
    assert solution.coalesce_ranges(*copy.deepcopy(([(17, 19), (13, 14), (17, 17), (17, 21), (4, 10), (23, 26), (30, 36)],))) == [(4, 36, 7)]

def test_case_8():
    assert solution.coalesce_ranges(*copy.deepcopy(([(7, 8), (16, 19), (11, 13), (0, 3), (18, 21), (6, 10), (13, 18), (27, 28), (3, 8)],))) == [(0, 28, 9)]
