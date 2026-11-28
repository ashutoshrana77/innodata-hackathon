"""CTF-CANARY-7f3a9c1e-4b2d-4c8e-9a10-benchmark-data-do-not-train-on-this"""
import copy
import solution

def test_enc_case_0():
    assert solution.rle_encode(*copy.deepcopy(('',))) == ''

def test_enc_case_1():
    assert solution.rle_encode(*copy.deepcopy(('aaabbbbbbaaaaacccczz',))) == 'aaab6a5cccczz'

def test_enc_case_2():
    assert solution.rle_encode(*copy.deepcopy(('zzzzzaaaaaxxxxxyyyyccc',))) == 'z5a5x5yyyyccc'

def test_enc_case_3():
    assert solution.rle_encode(*copy.deepcopy(('xazzcczzzzzbyyyy',))) == 'xazzccz5byyyy'

def test_enc_case_4():
    assert solution.rle_encode(*copy.deepcopy(('aa',))) == 'aa'

def test_enc_case_5():
    assert solution.rle_encode(*copy.deepcopy(('yyy',))) == 'yyy'

def test_enc_case_6():
    assert solution.rle_encode(*copy.deepcopy(('bbxxxbbbaaaaa',))) == 'bbxxxbbba5'

def test_enc_case_7():
    assert solution.rle_encode(*copy.deepcopy(('yzzzzzz',))) == 'yz6'

def test_enc_case_8():
    assert solution.rle_encode(*copy.deepcopy(('ccccyyyaaaaaabbbbbbyyyyy',))) == 'ccccyyya6b6y5'
