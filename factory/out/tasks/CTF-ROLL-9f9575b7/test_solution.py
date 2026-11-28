"""CTF-CANARY-7f3a9c1e-4b2d-4c8e-9a10-benchmark-data-do-not-train-on-this"""
import copy
import solution

def test_case_0():
    assert solution.rolling_min(*copy.deepcopy(([],))) == []

def test_case_1():
    assert solution.rolling_min(*copy.deepcopy(([5, -5, 14],))) == []

def test_case_2():
    assert solution.rolling_min(*copy.deepcopy(([15, -5, 9, 2],))) == [0]

def test_case_3():
    assert solution.rolling_min(*copy.deepcopy(([3, 3, 9, -8, 1],))) == [0]

def test_case_4():
    assert solution.rolling_min(*copy.deepcopy(([-5, 20, 7, 1, 3, 4, -2, -5, -7, -7, 7, 5, 12, 12],))) == [0, 1, 0, 0, 0, 5]

def test_case_5():
    assert solution.rolling_min(*copy.deepcopy(([12, -9, 15, -1, -1],))) == [0]

def test_case_6():
    assert solution.rolling_min(*copy.deepcopy(([16, -3, 18, -9],))) == [0]

def test_case_7():
    assert solution.rolling_min(*copy.deepcopy(([-5, -3, 11, 14, -4, -5, 16, 7, 8, 18, 3, -3, 15, 11, 18],))) == [0, 0, 0, 7, 0, 0]

def test_case_8():
    assert solution.rolling_min(*copy.deepcopy(([14, -6, 1, -8, -5, 4, -2, 1, -8],))) == [0, 0, 0]
