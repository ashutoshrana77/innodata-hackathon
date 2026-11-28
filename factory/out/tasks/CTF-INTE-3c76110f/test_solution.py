"""CTF-CANARY-7f3a9c1e-4b2d-4c8e-9a10-benchmark-data-do-not-train-on-this"""
import copy
import solution

def test_case_0():
    assert solution.merge_ranges(*copy.deepcopy(([],))) == []

def test_case_1():
    assert solution.merge_ranges(*copy.deepcopy(([(9, 12)],))) == [(9, 12)]

def test_case_2():
    assert solution.merge_ranges(*copy.deepcopy(([(13, 13), (27, 27)],))) == [(13, 13), (27, 27)]

def test_case_3():
    assert solution.merge_ranges(*copy.deepcopy(([(22, 24), (6, 6), (12, 15)],))) == [(6, 6), (12, 15), (22, 24)]

def test_case_4():
    assert solution.merge_ranges(*copy.deepcopy(([(8, 11), (23, 25), (7, 12), (1, 7), (16, 22), (21, 26), (10, 16)],))) == [(1, 26)]

def test_case_5():
    assert solution.merge_ranges(*copy.deepcopy(([(11, 11), (5, 6), (9, 11), (16, 22), (26, 28), (8, 8), (8, 11), (15, 20), (26, 28)],))) == [(5, 11), (15, 22), (26, 28)]

def test_case_6():
    assert solution.merge_ranges(*copy.deepcopy(([(30, 36), (3, 8), (14, 17), (9, 14), (17, 20), (12, 18), (29, 34), (28, 33)],))) == [(3, 20), (28, 36)]

def test_case_7():
    assert solution.merge_ranges(*copy.deepcopy(([(3, 3), (4, 5), (13, 16), (26, 27), (12, 16), (13, 14), (1, 4), (28, 29), (16, 21)],))) == [(1, 5), (12, 21), (26, 29)]

def test_case_8():
    assert solution.merge_ranges(*copy.deepcopy(([(22, 27), (14, 19), (4, 6), (28, 29), (18, 19), (8, 8), (24, 27), (17, 23)],))) == [(4, 8), (14, 29)]
