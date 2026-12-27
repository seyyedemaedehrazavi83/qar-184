FREE_HOURSE = 2
RATE = 4
DAILY_CAP = RATE * 5
MIN_LEN = 9
MAX_LEN = MIN_LEN + 4


def parking_fee(hours):
    if hours <= FREE_HOURSE:
        return 0
    fee = RATE * (hours - FREE_HOURSE)
    if fee > DAILY_CAP:
        fee = DAILY_CAP
    return fee


def is_valid_code(code):
    if len(code) < MIN_LEN:
        return False
    if len(code) > MAX_LEN:
        return False
    if "" in code :
        return False
    return True