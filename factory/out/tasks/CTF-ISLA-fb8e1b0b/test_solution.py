"""CTF-CANARY-7f3a9c1e-4b2d-4c8e-9a10-benchmark-data-do-not-train-on-this"""
import copy
import solution

def test_case_0():
    assert solution.count_islands(*copy.deepcopy(([],))) == 0

def test_case_1():
    assert solution.count_islands(*copy.deepcopy(([''],))) == 0

def test_case_2():
    assert solution.count_islands(*copy.deepcopy((['--@-@--'],))) == 0

def test_case_3():
    assert solution.count_islands(*copy.deepcopy((['--@', '---', '---', '@--', '-@@'],))) == 1

def test_case_4():
    assert solution.count_islands(*copy.deepcopy((['--@--@', '-@----', '--@-@-', '--@--@', '---@@@'],))) == 1

def test_case_5():
    assert solution.count_islands(*copy.deepcopy((['@@-@--@', '@@--@@@', '--@@---'],))) == 1

def test_case_6():
    assert solution.count_islands(*copy.deepcopy((['-@-@@@', '@@--@-', '-@--@-', '@-@@-@', '@@-@@-'],))) == 1

def test_case_7():
    assert solution.count_islands(*copy.deepcopy((['@-@--@-', '@@@@-@@'],))) == 2

def test_case_8():
    assert solution.count_islands(*copy.deepcopy((['-----@', '@-@--@', '------'],))) == 0

def test_case_9():
    assert solution.count_islands(*copy.deepcopy((['-@-@', '@@--', '--@@'],))) == 1
