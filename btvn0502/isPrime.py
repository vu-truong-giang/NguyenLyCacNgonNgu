import math

def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True


def primes_up_to(n):
    return [i for i in range(2, n + 1) if is_prime(i)]


print(primes_up_to(20))
# [2, 3, 5, 7, 11, 13, 17, 19]