"""CTF-CANARY-7f3a9c1e-4b2d-4c8e-9a10-benchmark-data-do-not-train-on-this"""
import copy
import solution

def test_case_0():
    assert solution.merge_ranges(*copy.deepcopy(([],))) == []

def test_case_1():
    assert solution.merge_ranges(*copy.deepcopy(([(3, 5)],))) == [(3, 5)]

def test_case_2():
    assert solution.merge_ranges(*copy.deepcopy(([(3, 8), (29, 31)],))) == [(3, 8), (29, 31)]

def test_case_3():
    assert solution.merge_ranges(*copy.deepcopy(([(27, 30), (10, 12), (19, 20)],))) == [(10, 12), (19, 20), (27, 30)]

def test_case_4():
    assert solution.merge_ranges(*copy.deepcopy(([(22, 22), (20, 22), (25, 27), (29, 34), (13, 18), (25, 30), (10, 10), (16, 22), (10, 16)],))) == [(10, 34)]

def test_case_5():
    assert solution.merge_ranges(*copy.deepcopy(([(5, 6), (13, 14), (0, 0), (20, 25), (1, 7), (20, 25)],))) == [(0, 7), (13, 14), (20, 25)]

def test_case_6():
    assert solution.merge_ranges(*copy.deepcopy(([(15, 16), (1, 7), (15, 16), (7, 11), (4, 7)],))) == [(1, 11), (15, 16)]

def test_case_7():
    assert solution.merge_ranges(*copy.deepcopy(([(21, 22), (13, 17), (10, 11), (27, 32), (22, 25), (10, 15)],))) == [(10, 17), (21, 32)]

def test_case_8():
    assert solution.merge_ranges(*copy.deepcopy(([(8, 10), (3, 7), (12, 18)],))) == [(3, 18)]
