"""CTF-CANARY-7f3a9c1e-4b2d-4c8e-9a10-benchmark-data-do-not-train-on-this"""
import copy
import solution

def test_case_0():
    assert solution.rolling_range(*copy.deepcopy(([],))) == []

def test_case_1():
    assert solution.rolling_range(*copy.deepcopy(([14, 15],))) == []

def test_case_2():
    assert solution.rolling_range(*copy.deepcopy(([12, -5, 20],))) == [25]

def test_case_3():
    assert solution.rolling_range(*copy.deepcopy(([13, 8, 10, 7],))) == [5, 3]

def test_case_4():
    assert solution.rolling_range(*copy.deepcopy(([11, 16, 1, 12, -8, 6, -1, 0, 19, -2, 5, -8, 15, -5, 18, -5],))) == [15, 15, 20, 20, 14, 7, 20, 21, 21, 13, 23, 23, 23, 23]

def test_case_5():
    assert solution.rolling_range(*copy.deepcopy(([3, 19, 6, 1, 8, 0, 4, 0, 0, 10, 6, -8, 14, 3, 3],))) == [16, 18, 7, 8, 8, 4, 4, 10, 10, 18, 22, 22, 11]

def test_case_6():
    assert solution.rolling_range(*copy.deepcopy(([16, 8, 2, 10],))) == [14, 8]

def test_case_7():
    assert solution.rolling_range(*copy.deepcopy(([-9, -1, 1],))) == [10]

def test_case_8():
    assert solution.rolling_range(*copy.deepcopy(([19, 12, -8, -8, -8, 20, -9, 4, 12, 3, 12, -6, 14, 10, 8, 14],))) == [27, 20, 0, 28, 29, 29, 21, 9, 9, 18, 20, 20, 6, 6]
