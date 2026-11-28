"""CTF-CANARY-7f3a9c1e-4b2d-4c8e-9a10-benchmark-data-do-not-train-on-this"""
import copy
import solution

def test_enc_case_0():
    assert solution.rle_encode(*copy.deepcopy(('',))) == ''

def test_enc_case_1():
    assert solution.rle_encode(*copy.deepcopy(('yyybyyyyy',))) == 'yyyb5y'

def test_enc_case_2():
    assert solution.rle_encode(*copy.deepcopy(('zzzzzzyyyyyyzzzz',))) == '6z6yzzzz'

def test_enc_case_3():
    assert solution.rle_encode(*copy.deepcopy(('ccccyyyzzzzyyyyyyzzz',))) == 'ccccyyyzzzz6yzzz'

def test_enc_case_4():
    assert solution.rle_encode(*copy.deepcopy(('xxxxaabbyzzzzzzcccccbbbbbyyy',))) == 'xxxxaabby6z5c5byyy'

def test_enc_case_5():
    assert solution.rle_encode(*copy.deepcopy(('xxxxxaabbbczzcccccczzzzzbbbbbb',))) == '5xaabbbczz6c5z6b'

def test_enc_case_6():
    assert solution.rle_encode(*copy.deepcopy(('yyyyyyzxxxcccccczyyyyzzzzzz',))) == '6yzxxx6czyyyy6z'

def test_enc_case_7():
    assert solution.rle_encode(*copy.deepcopy(('axxxzzzbbbbbbxxxxxzzzzzyyyy',))) == 'axxxzzz6b5x5zyyyy'

def test_enc_case_8():
    assert solution.rle_encode(*copy.deepcopy(('zyyyyybbbbbb',))) == 'z5y6b'

def test_dec_case_0():
    assert solution.rle_decode(*copy.deepcopy(('',))) == ''

def test_dec_case_1():
    assert solution.rle_decode(*copy.deepcopy(('yyyb5y',))) == 'yyybyyyyy'

def test_dec_case_2():
    assert solution.rle_decode(*copy.deepcopy(('6z6yzzzz',))) == 'zzzzzzyyyyyyzzzz'

def test_dec_case_3():
    assert solution.rle_decode(*copy.deepcopy(('ccccyyyzzzz6yzzz',))) == 'ccccyyyzzzzyyyyyyzzz'

def test_dec_case_4():
    assert solution.rle_decode(*copy.deepcopy(('xxxxaabby6z5c5byyy',))) == 'xxxxaabbyzzzzzzcccccbbbbbyyy'

def test_dec_case_5():
    assert solution.rle_decode(*copy.deepcopy(('5xaabbbczz6c5z6b',))) == 'xxxxxaabbbczzcccccczzzzzbbbbbb'

def test_dec_case_6():
    assert solution.rle_decode(*copy.deepcopy(('6yzxxx6czyyyy6z',))) == 'yyyyyyzxxxcccccczyyyyzzzzzz'

def test_dec_case_7():
    assert solution.rle_decode(*copy.deepcopy(('axxxzzz6b5x5zyyyy',))) == 'axxxzzzbbbbbbxxxxxzzzzzyyyy'

def test_dec_case_8():
    assert solution.rle_decode(*copy.deepcopy(('z5y6b',))) == 'zyyyyybbbbbb'
