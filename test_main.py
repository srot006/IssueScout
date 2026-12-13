
from main import check_language

def test_valid_language():
    assert check_language("python") == True

def test_invalid_language():
    assert check_language("randomlanguage") == False
