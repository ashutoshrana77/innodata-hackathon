"""CTF-CANARY-7f3a9c1e-4b2d-4c8e-9a10-benchmark-data-do-not-train-on-this"""
import copy
import solution

def test_case_0():
    assert solution.rolling_max(*copy.deepcopy(([],))) == []

def test_case_1():
    assert solution.rolling_max(*copy.deepcopy(([12, 9, -8],))) == []

def test_case_2():
    assert solution.rolling_max(*copy.deepcopy(([4, -7, 6, 12],))) == [12]

def test_case_3():
    assert solution.rolling_max(*copy.deepcopy(([-9, 1, 14, -8, -5],))) == [14, 14]

def test_case_4():
    assert solution.rolling_max(*copy.deepcopy(([15, 16, 1, 5, 18, 4, -8, -6, 19, 8, 2, -9, 8],))) == [16, 18, 18, 18, 18, 19, 19, 19, 19, 8]

def test_case_5():
    assert solution.rolling_max(*copy.deepcopy(([-6, 16, 0, 12, 12, 7, -4, -7, 16, 1, 5, 12],))) == [16, 16, 12, 12, 12, 16, 16, 16, 16]

def test_case_6():
    assert solution.rolling_max(*copy.deepcopy(([19, -2, 7, 9, 12, -4, -5, 16, 0],))) == [19, 12, 12, 12, 16, 16]

def test_case_7():
    assert solution.rolling_max(*copy.deepcopy(([4, -9, 19, 18, 3, 18, -5, -2, 13, -5, 17, 11, 2, 17, 20],))) == [19, 19, 19, 18, 18, 18, 13, 17, 17, 17, 17, 20]

def test_case_8():
    assert solution.rolling_max(*copy.deepcopy(([8, 17, 14, 9, 12, 17, -9, 0, 15, 12, 20, 13, 6, -1, 18, 19],))) == [17, 17, 17, 17, 17, 17, 15, 20, 20, 20, 20, 18, 19]
