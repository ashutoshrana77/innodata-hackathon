"""CTF-CANARY-7f3a9c1e-4b2d-4c8e-9a10-benchmark-data-do-not-train-on-this"""
import copy
import solution

def test_case_0():
    assert solution.rolling_sum(*copy.deepcopy(([],))) == []

def test_case_1():
    assert solution.rolling_sum(*copy.deepcopy(([-9, 12, 18, 15],))) == []

def test_case_2():
    assert solution.rolling_sum(*copy.deepcopy(([-8, -2, 20, 10, -5],))) == [30]

def test_case_3():
    assert solution.rolling_sum(*copy.deepcopy(([15, -1, -1, 11, 12, 18],))) == [38, 41]

def test_case_4():
    assert solution.rolling_sum(*copy.deepcopy(([20, 17, 1, 3, -6, -5, 14, 7, 9],))) == [41, 21, 18, 24, 30]

def test_case_5():
    assert solution.rolling_sum(*copy.deepcopy(([11, 5, 4, 9, 20, -5],))) == [49, 38]

def test_case_6():
    assert solution.rolling_sum(*copy.deepcopy(([2, 4, 0, 1, -3, 4, 8, 11, -6, -3, 5, 0, 9],))) == [7, 9, 13, 24, 23, 23, 24, 16, 14]

def test_case_7():
    assert solution.rolling_sum(*copy.deepcopy(([15, -8, -4, 11, 10, 6, -8, 13, 14, -4, 2, -2, -8, -9, 9, 5],))) == [36, 27, 27, 40, 43, 33, 29, 29, 16, 2, 11, 14]

def test_case_8():
    assert solution.rolling_sum(*copy.deepcopy(([10, 14, 0, 5, 19],))) == [48]
