"""CTF-CANARY-7f3a9c1e-4b2d-4c8e-9a10-benchmark-data-do-not-train-on-this"""
import copy
import solution

def test_case_0():
    assert solution.token_counts(*copy.deepcopy(('',))) == []

def test_case_1():
    assert solution.token_counts(*copy.deepcopy((' ',))) == []

def test_case_2():
    assert solution.token_counts(*copy.deepcopy(('7//daprilu/DAPRILU::priten:::daprilu;7;;;',))) == [('daprilu', 3), ('priten', 1)]

def test_case_3():
    assert solution.token_counts(*copy.deepcopy((';priten///priten;lusa//lusa;;;lu   ',))) == [('lusa', 2), ('priten', 2), ('lu', 1)]

def test_case_4():
    assert solution.token_counts(*copy.deepcopy(('priten;;;DAPRILU x///x;;x::PRITEN lusa/daprilu;7;X//',))) == [('daprilu', 2), ('priten', 2), ('lusa', 1)]

def test_case_5():
    assert solution.token_counts(*copy.deepcopy(('lusa;;priten/lusa::LU//x   priten::priten;7/',))) == [('priten', 3), ('lusa', 2), ('lu', 1)]

def test_case_6():
    assert solution.token_counts(*copy.deepcopy((' lu daprilu::lu;;priten::lusa:',))) == [('lu', 2), ('daprilu', 1), ('lusa', 1), ('priten', 1)]

def test_case_7():
    assert solution.token_counts(*copy.deepcopy(('//42   x::',))) == []

def test_case_8():
    assert solution.token_counts(*copy.deepcopy((':DAPRILU:DAPRILU:::daprilu:lu X daprilu::',))) == [('daprilu', 4), ('lu', 1)]
