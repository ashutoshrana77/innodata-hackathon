"""CTF-CANARY-7f3a9c1e-4b2d-4c8e-9a10-benchmark-data-do-not-train-on-this"""
import copy
import solution

def test_case_0():
    assert solution.rolling_sum(*copy.deepcopy(([],))) == []

def test_case_1():
    assert solution.rolling_sum(*copy.deepcopy(([20, -4, 4, 16, 14],))) == []

def test_case_2():
    assert solution.rolling_sum(*copy.deepcopy(([16, -6, 3, -4, -9, 10],))) == [29]

def test_case_3():
    assert solution.rolling_sum(*copy.deepcopy(([19, -5, 18, 11, 12, -5, 6],))) == [60]

def test_case_4():
    assert solution.rolling_sum(*copy.deepcopy(([17, 12, 15, 19, -8, 20, 20, 6, -5, 0, -2, 2],))) == [83, 65, 28]

def test_case_5():
    assert solution.rolling_sum(*copy.deepcopy(([-4, -7, 12, 2, 7, 11],))) == [32]

def test_case_6():
    assert solution.rolling_sum(*copy.deepcopy(([17, 0, 12, 10, 17, -7, 11, 15, 8, 0, -1],))) == [56, 61]

def test_case_7():
    assert solution.rolling_sum(*copy.deepcopy(([19, 19, -4, 12, 8, -6, 0, -8, 18, -5, 7, -4, 0, 11, 10],))) == [58, 38, 25, 28]

def test_case_8():
    assert solution.rolling_sum(*copy.deepcopy(([-6, 20, 19, 20, -9, -4, 20, 4, 13, -4, 1, 19, 13, 9, -4],))) == [59, 57, 57, 42]
