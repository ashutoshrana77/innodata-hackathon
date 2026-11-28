"""CTF-CANARY-7f3a9c1e-4b2d-4c8e-9a10-benchmark-data-do-not-train-on-this"""
import copy
import solution

def test_case_0():
    assert solution.rolling_sum(*copy.deepcopy(([],))) == []

def test_case_1():
    assert solution.rolling_sum(*copy.deepcopy(([-8, 17],))) == []

def test_case_2():
    assert solution.rolling_sum(*copy.deepcopy(([16, -5, 4],))) == [15]

def test_case_3():
    assert solution.rolling_sum(*copy.deepcopy(([-8, -1, -5, 16],))) == [-14, 10]

def test_case_4():
    assert solution.rolling_sum(*copy.deepcopy(([3, 4, 5],))) == [12]

def test_case_5():
    assert solution.rolling_sum(*copy.deepcopy(([8, -9, 13, 4, 2, 13],))) == [12, 8, 19, 19]

def test_case_6():
    assert solution.rolling_sum(*copy.deepcopy(([2, -5, -3, 3, 0, 20, 15, 10, 20, -8, 17, -4, -4],))) == [-6, -5, 0, 23, 35, 45, 45, 22, 29, 5, 9]

def test_case_7():
    assert solution.rolling_sum(*copy.deepcopy(([-2, 14, 9, 2, 19, 11, -5, 12, 8, -8, 7, 1, 5, -9, 7, 17],))) == [21, 25, 30, 32, 25, 18, 15, 12, 7, 0, 13, -3, 3, 15]

def test_case_8():
    assert solution.rolling_sum(*copy.deepcopy(([4, 10, 11, 3, -1, 5, 12, 6, 9, -4, 7, -1, 12, 20, 0, 16],))) == [25, 24, 13, 7, 16, 23, 27, 11, 12, 2, 18, 31, 32, 36]
