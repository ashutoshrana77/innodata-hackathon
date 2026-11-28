"""CTF-CANARY-7f3a9c1e-4b2d-4c8e-9a10-benchmark-data-do-not-train-on-this"""
import copy
import solution

def test_case_0():
    assert solution.count_islands(*copy.deepcopy(([],))) == 0

def test_case_1():
    assert solution.count_islands(*copy.deepcopy(([''],))) == 0

def test_case_2():
    assert solution.count_islands(*copy.deepcopy((['X_X___', '______', 'X_X__X'],))) == 5

def test_case_3():
    assert solution.count_islands(*copy.deepcopy((['_X_X_'],))) == 2

def test_case_4():
    assert solution.count_islands(*copy.deepcopy((['_XX', '___', 'X__', '__X', '__X', '__X'],))) == 3

def test_case_5():
    assert solution.count_islands(*copy.deepcopy((['X____X', '___X_X', '__XX__', 'X_XXXX', '_XX___', '______', 'X_X___'],))) == 6

def test_case_6():
    assert solution.count_islands(*copy.deepcopy((['__X_XX', 'X____X', 'XX_XX_', '______', 'XX___X', '__X_XX'],))) == 7

def test_case_7():
    assert solution.count_islands(*copy.deepcopy((['XXXX_', 'XX_X_'],))) == 1

def test_case_8():
    assert solution.count_islands(*copy.deepcopy((['_', 'X', 'X', 'X'],))) == 1

def test_case_9():
    assert solution.count_islands(*copy.deepcopy((['X', 'X'],))) == 1
