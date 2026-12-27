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




# ---------------------


def parking_fee(hours):
    """
    محاسبه هزینه پارکینگ بر اساس تعداد ساعات پارک.
    ورودی: تعداد ساعات پارک (hours)
    خروجی: هزینه پارکینگ (عدد)
    """





def is_valid_code(code):
    """
    بررسی معتبر بودن کد از نظر طول و نداشتن فاصله.
    ورودی: کد موردنظر (code)
    خروجی: درست (True) در صورت معتبر بودن، در غیر این صورت نادرست (False)
    """