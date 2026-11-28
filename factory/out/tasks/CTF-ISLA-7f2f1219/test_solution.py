"""CTF-CANARY-7f3a9c1e-4b2d-4c8e-9a10-benchmark-data-do-not-train-on-this"""
import copy
import solution

def test_case_0():
    assert solution.island_sizes(*copy.deepcopy(([],))) == []

def test_case_1():
    assert solution.island_sizes(*copy.deepcopy(([''],))) == []

def test_case_2():
    assert solution.island_sizes(*copy.deepcopy((['__', '__', '_X', '__', 'X_', '_X'],))) == []

def test_case_3():
    assert solution.island_sizes(*copy.deepcopy((['_XX_XX_', 'X__XX_X', '____XXX', '_XX____', '__X____', '_X__XXX', 'XX_XXX_'],))) == [11, 6, 6]

def test_case_4():
    assert solution.island_sizes(*copy.deepcopy((['X_____'],))) == []

def test_case_5():
    assert solution.island_sizes(*copy.deepcopy((['X_____', '_X__X_'],))) == []

def test_case_6():
    assert solution.island_sizes(*copy.deepcopy((['_', 'X'],))) == []

def test_case_7():
    assert solution.island_sizes(*copy.deepcopy((['_____X', '___XX_', 'XXXX__'],))) == [7]

def test_case_8():
    assert solution.island_sizes(*copy.deepcopy((['_XXX_X', '_XX__X', '____XX', '___X__', '__X___', '___X__'],))) == [7, 5]

def test_case_9():
    assert solution.island_sizes(*copy.deepcopy((['X', 'X', '_', 'X'],))) == []
