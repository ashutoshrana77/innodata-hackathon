"""CTF-CANARY-7f3a9c1e-4b2d-4c8e-9a10-benchmark-data-do-not-train-on-this"""
import copy
import solution

def test_case_0():
    assert solution.merge_ranges(*copy.deepcopy(([],))) == []

def test_case_1():
    assert solution.merge_ranges(*copy.deepcopy(([(0, 1)],))) == [(0, 1)]

def test_case_2():
    assert solution.merge_ranges(*copy.deepcopy(([(28, 31), (3, 8)],))) == [(3, 8), (28, 31)]

def test_case_3():
    assert solution.merge_ranges(*copy.deepcopy(([(2, 2), (8, 12), (9, 13), (8, 10), (2, 6), (13, 17), (11, 16)],))) == [(2, 6), (8, 17)]

def test_case_4():
    assert solution.merge_ranges(*copy.deepcopy(([(0, 6), (9, 13), (12, 15), (4, 7)],))) == [(0, 7), (9, 15)]

def test_case_5():
    assert solution.merge_ranges(*copy.deepcopy(([(5, 5), (25, 26), (27, 27), (6, 9), (9, 10), (12, 18)],))) == [(5, 10), (12, 18), (25, 27)]

def test_case_6():
    assert solution.merge_ranges(*copy.deepcopy(([(22, 25), (7, 10), (27, 30)],))) == [(7, 10), (22, 25), (27, 30)]

def test_case_7():
    assert solution.merge_ranges(*copy.deepcopy(([(10, 15), (11, 17), (15, 17), (23, 29), (19, 19), (29, 34), (22, 25), (25, 26), (21, 24)],))) == [(10, 17), (19, 19), (21, 34)]

def test_case_8():
    assert solution.merge_ranges(*copy.deepcopy(([(29, 30), (24, 29), (19, 24), (17, 19)],))) == [(17, 30)]
