"""CTF-CANARY-7f3a9c1e-4b2d-4c8e-9a10-benchmark-data-do-not-train-on-this"""
import copy
import solution

def test_enc_case_0():
    assert solution.rle_encode(*copy.deepcopy(('',))) == ''

def test_enc_case_1():
    assert solution.rle_encode(*copy.deepcopy(('bbaaaaaa',))) == 'bb6a'

def test_enc_case_2():
    assert solution.rle_encode(*copy.deepcopy(('xxxxbxxxxx',))) == '4xb5x'

def test_enc_case_3():
    assert solution.rle_encode(*copy.deepcopy(('xaaaaaxxxxccccaaa',))) == 'x5a4x4caaa'

def test_enc_case_4():
    assert solution.rle_encode(*copy.deepcopy(('xxxcyyyzzzzzzxxxxxx',))) == 'xxxcyyy6z6x'

def test_enc_case_5():
    assert solution.rle_encode(*copy.deepcopy(('bcz',))) == 'bcz'

def test_enc_case_6():
    assert solution.rle_encode(*copy.deepcopy(('yyyyyyzzzzyy',))) == '6y4zyy'

def test_enc_case_7():
    assert solution.rle_encode(*copy.deepcopy(('yyyyybbbb',))) == '5y4b'

def test_enc_case_8():
    assert solution.rle_encode(*copy.deepcopy(('cccccczzzyyyyccccxxxx',))) == '6czzz4y4c4x'
