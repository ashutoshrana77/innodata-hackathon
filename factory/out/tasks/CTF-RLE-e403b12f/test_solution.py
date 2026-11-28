"""CTF-CANARY-7f3a9c1e-4b2d-4c8e-9a10-benchmark-data-do-not-train-on-this"""
import copy
import solution

def test_enc_case_0():
    assert solution.rle_encode(*copy.deepcopy(('',))) == ''

def test_enc_case_1():
    assert solution.rle_encode(*copy.deepcopy(('ccccccaaaxxxccccaaa',))) == '6caaaxxxccccaaa'

def test_enc_case_2():
    assert solution.rle_encode(*copy.deepcopy(('yyyyyzc',))) == '5yzc'

def test_enc_case_3():
    assert solution.rle_encode(*copy.deepcopy(('xxaaaazzzzzzaaaccccbbbbbxxbbbbb',))) == 'xxaaaa6zaaacccc5bxx5b'

def test_enc_case_4():
    assert solution.rle_encode(*copy.deepcopy(('zzzzzaaaaaccczzzzzzbb',))) == '5z5accc6zbb'

def test_enc_case_5():
    assert solution.rle_encode(*copy.deepcopy(('bbbaaaccc',))) == 'bbbaaaccc'

def test_enc_case_6():
    assert solution.rle_encode(*copy.deepcopy(('cccccbcyyyyzzzyyyzzzzzxxxx',))) == '5cbcyyyyzzzyyy5zxxxx'

def test_enc_case_7():
    assert solution.rle_encode(*copy.deepcopy(('yyyyyyzbbbaaa',))) == '6yzbbbaaa'

def test_enc_case_8():
    assert solution.rle_encode(*copy.deepcopy(('zzzzbbbbzzzzaaaaazbbbbb',))) == 'zzzzbbbbzzzz5az5b'
