import random


def random_email():
    return f'test_user{random.randint(0, 9999)}@{random.randint(0, 999)}.com'

def random_invalid_email():
    return f'test_user{random.randint(0, 9999)}.com'

def random_password():
    return str(random.randint(100, 100000))

def random_ad_name():
    return f'Test{random.randint(0, 9999)}'

def random_ad_description():
    return f'Test description {random.randint(0, 9999)}'

def random_ad_price():
    return random.randint(100, 10000)
