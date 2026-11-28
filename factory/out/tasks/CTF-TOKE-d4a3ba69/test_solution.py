"""CTF-CANARY-7f3a9c1e-4b2d-4c8e-9a10-benchmark-data-do-not-train-on-this"""
import copy
import solution

def test_case_0():
    assert solution.token_counts(*copy.deepcopy(('',))) == []

def test_case_1():
    assert solution.token_counts(*copy.deepcopy((',',))) == []

def test_case_2():
    assert solution.token_counts(*copy.deepcopy(('//7,vopri,,,neda//7//NEDA,,,nelu,,rotensa,,rotensa///',))) == [('neda', 2), ('rotensa', 2), ('nelu', 1), ('vopri', 1)]

def test_case_3():
    assert solution.token_counts(*copy.deepcopy((',,vopri/nelu/VOPRI///rotensa,,,7,,,',))) == [('vopri', 2), ('nelu', 1), ('rotensa', 1)]

def test_case_4():
    assert solution.token_counts(*copy.deepcopy((',,nelu//neda,,,vopri//vopri,,,x//vopri,,,',))) == [('vopri', 3), ('neda', 1), ('nelu', 1)]

def test_case_5():
    assert solution.token_counts(*copy.deepcopy(('/nelu///42,neda,,NELU//roda/x,,NELU,,x///',))) == [('nelu', 3), ('42', 1), ('neda', 1), ('roda', 1)]

def test_case_6():
    assert solution.token_counts(*copy.deepcopy((',x,,,NELU,,NEDA,,,neda//VOPRI///',))) == [('neda', 2), ('nelu', 1), ('vopri', 1)]

def test_case_7():
    assert solution.token_counts(*copy.deepcopy(('VOPRI/42,,,',))) == [('42', 1), ('vopri', 1)]

def test_case_8():
    assert solution.token_counts(*copy.deepcopy(('//x,,vopri/7,rotensa//roda/7/',))) == [('roda', 1), ('rotensa', 1), ('vopri', 1)]
