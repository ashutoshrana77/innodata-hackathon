"""CTF-CANARY-7f3a9c1e-4b2d-4c8e-9a10-benchmark-data-do-not-train-on-this"""
import copy
import solution

def test_case_0():
    assert solution.token_counts(*copy.deepcopy(('',))) == []

def test_case_1():
    assert solution.token_counts(*copy.deepcopy(('/',))) == []

def test_case_2():
    assert solution.token_counts(*copy.deepcopy(('--PRI/x;SA///NE//7///42---mi;',))) == [('pri', 1)]

def test_case_3():
    assert solution.token_counts(*copy.deepcopy(('-PRI;;mi;;;X--',))) == [('pri', 1)]

def test_case_4():
    assert solution.token_counts(*copy.deepcopy((';pri/42;;pri///NE//x---7///NE;;',))) == [('pri', 2)]

def test_case_5():
    assert solution.token_counts(*copy.deepcopy(('X///X-7///pri;;lusaka/pri-pri;;7//42;;ne--',))) == [('pri', 3), ('lusaka', 1)]

def test_case_6():
    assert solution.token_counts(*copy.deepcopy((';PRI//mi;;;X-7//',))) == [('pri', 1)]

def test_case_7():
    assert solution.token_counts(*copy.deepcopy(('-prinesa;;prinesa;;pri;;;SA///',))) == [('prinesa', 2), ('pri', 1)]

def test_case_8():
    assert solution.token_counts(*copy.deepcopy(('lusaka-7;mi--42/',))) == [('lusaka', 1)]
