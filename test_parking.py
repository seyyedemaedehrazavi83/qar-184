from parking import parking_fee, is_valid_code

def test_parking_fee():
    # check free parking
    assert parking_fee(2) == 0

    # check normal fee
    assert parking_fee(3) == 4

    # check maximum fee
    assert parking_fee(10) == 20


def test_is_valid_code():
    # check correct code
    assert is_valid_code("123456789") == True

    # check short code
    assert is_valid_code("12345678") == False

    # check long code
    assert is_valid_code("12345678901234") == False

    # check empty
    assert is_valid_code("") == False


# ------   #


from parking import parking_fee


def test_normal_case():
    # check normal 4 hours
    assert parking_fee(4) == 8


def test_free_limit():
    # check 2 free hours
    assert parking_fee(2) == 0


def test_after_free_limit():
    # check 3 hours
    assert parking_fee(3) == 4


def test_cap_limit():
    # check 6 hours
    assert parking_fee(6) == 16


def test_after_cap_limit():
    # check 7 hours
    assert parking_fee(7) == 20


def test_more_than_cap():
    # check 8 hours
    assert parking_fee(8) == 20


def test_zero_hours():
    # check zero hours
    assert parking_fee(0) == 0